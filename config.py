import os
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

#1、确保导入任何配置前，环境变量已加载完毕

load_dotenv()

#2、初始化全局大模型实例
#   做工具调用时，温度为0.0，能保证大模型逻辑推理的最强稳定性

model = ChatOpenAI(
    model=os.getenv("MODEL_NAME", "deepseek-ai/DeepSeek-V4-Flash"),
    temperature=0.0
)
    