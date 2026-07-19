from langchain.agents import create_agent
from model import model
from prompt import SYSTEM_PROMPT
from tool import get_weather

agent = create_agent(
  model = model,  # model
  system_prompt = SYSTEM_PROMPT,  # 系统提示词
  tools = [get_weather],  # 工具列表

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


if __name__ == "__main__":
  invoke_agent("请给我一个北京的天气预报")