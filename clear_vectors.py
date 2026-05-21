#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""清空向量库和记忆数据库"""

import os
import sys
import io

# 修复 Windows GBK 编码问题
if sys.platform == "win32":
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

# 必须先加载环境变量
from dotenv import load_dotenv
load_dotenv()

dashscope_key = os.getenv("EMBED_API_KEY")
if dashscope_key:
    os.environ["DASHSCOPE_API_KEY"] = dashscope_key

from hello_agents.tools import RAGTool, MemoryTool

# 可能的 collection_name 列表
COLLECTION_NAMES = [
    "rag_knowledge_base",          # RAGTool 默认
    "hello_agents_rag_vectors",    # create_rag_pipeline 默认
    "hello_agents_vectors",        # QdrantConfig 默认 / .env 配置
]

def clear_rag():
    """清空 RAG 向量知识库"""
    for name in COLLECTION_NAMES:
        try:
            print(f"尝试清空 collection: {name} ...")
            rag = RAGTool(collection_name=name)
            result = rag.run({
                "action": "clear",
                "confirm": True,
            })
            print(f"  结果: {result}")
        except Exception as e:
            print(f"  跳过 ({e})")

def clear_memory():
    """清空 Memory 记忆"""
    try:
        print("清空 Memory 记忆 ...")
        mem = MemoryTool(user_id="default_user")
        result = mem.run({"action": "clear_all"})
        print(f"  结果: {result}")
    except Exception as e:
        print(f"  记忆清空失败: {e}")

    try:
        mem2 = MemoryTool(user_id="web_user")
        result = mem2.run({"action": "clear_all"})
        print(f"  web_user 结果: {result}")
    except Exception as e:
        print(f"  web_user 记忆清空失败: {e}")

if __name__ == "__main__":
    print("=" * 50)
    print("开始清空向量库...")
    print("=" * 50)
    clear_rag()
    print()
    clear_memory()
    print()
    print("=" * 50)
    print("清空完成！")
    print("=" * 50)