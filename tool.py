from langchain.tools import tool

@tool
def get_weather(location: str) -> str:
  """
  查询指定城市的当前天气。

  Args:
    location (str): 城市名称
  """

  return f"""{location}，查询成功，当前天气为晴转多云，温度为 25°C，体感温度为 27°C，相对湿度为 60%，风向为 东南风，风力为 3级。"""