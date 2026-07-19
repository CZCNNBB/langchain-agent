from langchain_openai import ChatOpenAI

API_KEY = "sk-xxxx"  # 模型服务提供的API KEY
BASE_URL = "https://api.siliconflow.cn/v1"   # 模型服务提供的API地址
MODEL_NAME = "Qwen/Qwen3-8B"  # 模型名称

model = ChatOpenAI(
  model = MODEL_NAME,
  api_key = API_KEY,
  base_url = BASE_URL
)