# main.py
from datetime import datetime
from typing import List, Optional

from fastapi import Depends, FastAPI
from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Session, create_engine, select

# ---------- 数据模型 ----------

class Message(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    sender: str
    content: str
    created_at: datetime = Field(default_factory=datetime.utcnow)


class MessageCreate(BaseModel):
    sender: str
    content: str


class MessageRead(BaseModel):
    id: int
    sender: str
    content: str
    created_at: datetime


# ---------- 数据库初始化 ----------

sqlite_file_name = "chat.db"
sqlite_url = f"sqlite:///{sqlite_file_name}"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})


def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session


# ---------- FastAPI 应用 ----------

app = FastAPI(title="Mellow Chat Backend")


@app.on_event("startup")
def on_startup():
    create_db_and_tables()
    # 预热数据库连接，避免冷启动延迟
    try:
        with Session(engine) as session:
            session.exec(select(Message).limit(1))
    except Exception:
        pass


# ---------- API ----------

@app.post("/messages", response_model=MessageRead)
def create_message(
    msg: MessageCreate,
    session: Session = Depends(get_session),
):
    message = Message(sender=msg.sender, content=msg.content)
    session.add(message)
    session.commit()
    session.refresh(message)
    return message


@app.get("/messages", response_model=List[MessageRead])
def list_messages(
    since_id: int = 0,
    limit: int = 50,
    session: Session = Depends(get_session),
):
    stmt = (
        select(Message)
        .where(Message.id > since_id)
        .order_by(Message.id)
        .limit(limit)
    )
    messages = session.exec(stmt).all()
    return messages
