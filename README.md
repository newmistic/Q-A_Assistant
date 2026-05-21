# 智能文档问答助手

基于 [HelloAgents](https://github.com/datawhalechina/hello-agents) 教程第八章的智能文档问答系统。

原始项目：[datawhalechina/hello-agents - chapter8/11_Q&A_Assistant.py](https://github.com/datawhalechina/hello-agents/blob/main/code/chapter8/11_Q%26A_Assistant.py)

## 功能

- 加载 PDF 文档并构建向量知识库
- 基于 RAG 的智能问答
- 学习历程记录（Memory）
- 学习笔记管理
- 学习报告生成
- Gradio Web UI

## 依赖安装

```bash
uv pip install "hello-agents[memory-rag]==0.2.9"
uv pip install gradio python-dotenv dashscope
```

## 配置

复制 `.env.example` 为 `.env` 并填入以下配置：

### 安装 spaCy 语言模型（用于实体提取）

```bash
python -m spacy download zh_core_web_sm
python -m spacy download en_core_web_sm
```

> 注意：每次重新创建虚拟环境或在新机器上部署时，都需要重新安装这些模型。

| 变量 | 说明 |
|------|------|
| `LLM_API_KEY` | LLM API 密钥 |
| `LLM_BASE_URL` | LLM 服务地址 |
| `LLM_MODEL_ID` | 模型名称 |
| `QDRANT_URL` | Qdrant 向量数据库地址 |
| `QDRANT_API_KEY` | Qdrant API 密钥 |
| `NEO4J_URI` | Neo4j 图数据库地址 |
| `NEO4J_USERNAME` | Neo4j 用户名 |
| `NEO4J_PASSWORD` | Neo4j 密码 |
| `EMBED_MODEL_TYPE` | 嵌入模型类型（如 `dashscope`） |
| `EMBED_API_KEY` | 嵌入模型 API 密钥 |

## 启动

```bash
python assistant.py
```

启动后访问 http://localhost:7860

## 清空向量库

如需清空 Qdrant 向量库和 Memory 记忆数据，运行：

```bash
python clear_vectors.py
```

## 运行效果展示

接下来是运行效果展示，进入主页面后需要先初始化助手，也就是加载我们的数据库，模型，API之类的载入操作。后传入PDF文档，并点击加载文档。

![图 1 问答助手主页面](images/1%20问答助手主页面.png)

第一个功能是智能问答，将可以基于上传的文档进行检索，并返回参考来源和相关资料的相似度计算，这是RAG tool能力的体现。

![图 2 问答助手主页面](images/2%20问答助手主页面.png)

第二个功能是学习笔记，可以对于相关概念进行勾选，以及撰写笔记内容，这一部分运用到Memory tool，将会存放你的个人笔记在数据库内，方便统计和后续返回整体的学习报告。

![图 3 问答助手主页面](images/3%20问答助手主页面.png)

最后是学习进度的统计和报告的生成，我们将可以看到使用助手期间加载的文档数量，提问次数，和笔记数量，最终将我们的问答结果和笔记整理为一个JSON文档返回。

![图 4 问答助手主页面](images/4%20问答助手主页面.png)

通过这个问答助手的案例，我们展示了如何使用RAGTool和MemoryTool构建一个完整的基于Web的智能文档问答系统。

启动后访问 http://localhost:7860
