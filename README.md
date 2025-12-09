# Mellow Chat Backend

一个简单的全员公共聊天室后端，支持文本消息收发。

## 功能

- ✅ POST /messages - 发送消息
- ✅ GET /messages - 拉取消息（支持增量更新）
- ✅ SQLite 数据库持久化
- ✅ FastAPI 自动 Swagger UI

## 快速开始

### 本地运行

```bash
# 安装依赖
pip install -r requirements.txt

# 启动服务器
python run.py
```

访问 http://localhost:8000/docs 查看 API 文档。

### API 示例

**发送消息**
```bash
curl -X POST "http://localhost:8000/messages" \
  -H "Content-Type: application/json" \
  -d '{"sender":"Michael","content":"Hello 浅影！"}'
```

**拉取消息**
```bash
curl "http://localhost:8000/messages?since_id=0&limit=50"
```

## 数据库

使用 SQLite，数据保存在 `chat.db` 文件中。

## 部署

可以在 Render 等平台部署此服务。
