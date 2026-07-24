from langchain.agents import create_agent
from model import model
from prompt import SYSTEM_PROMPT
from tool import get_weather
from memory import checkpoint
from schema import Weather

agent = create_agent(
  model = model,  # model
  system_prompt = SYSTEM_PROMPT,  # 系统提示词
  tools = [get_weather],  # 工具列表
  checkpointer = checkpoint,  # 检查点
  response_format = Weather,  # 响应格式

)

def invoke_agent(input: str):
  # 阻塞执行agent
  result = agent.invoke(
    {"messages": input},
    config = {
      "configurable": {"thread_id":"test_1"}
    }

  )
  print(result)

def stream_agent(input: str):
  # 流式执行agent
  for result in agent.stream(
    {"messages": input},
    config = {
      "configurable": {"thread_id":"test_1"}
    }
  ):
    print(result)

if __name__ == "__main__":
  stream_agent("请给我一个北京的天气预报")