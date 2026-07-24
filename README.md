# 用 LangChain 构建最简单的 Agent 🚀

本项目演示如何用 LangChain 的 `create_agent` 快速搭建一个带 **工具调用 + 短期记忆 + 结构化输出** 的天气助手。
所有文件都平铺在仓库根目录，方便一眼看清 Agent 的组成。

## 📁 最终结构

```text
langchain-agent/
├── model.py      # Model：Agent 的大脑
├── tool.py       # Tool：给 Model 增加外部能力
├── prompt.py     # Prompt：定义角色与回答风格
├── memory.py     # Checkpointer：保存对话历史
├── schema.py     # 结构化输出：约束最终回答的字段
├── main.py       # 入口：组装 Agent 并执行
└── README.md
```

> 💡 没有使用 `.env`，配置直接写在 `model.py` 里，便于录屏与课堂演示。

## 0️⃣ 创建虚拟环境

在 PowerShell 7 中执行：

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1

pip install langchain langchain-openai langgraph pydantic
```

依赖只装这几条，不额外维护 `requirements.txt`。

## 1️⃣ 准备 Model — `model.py`

```python
from langchain_openai import ChatOpenAI

API_KEY = "sk-xxxxxxxxxxxxxxxxxxxxxxxx"   # 模型服务提供的 API KEY
BASE_URL = "https://api.siliconflow.cn/v1"  # 模型服务提供的 API 地址
MODEL_NAME = "Qwen/Qwen3-8B"               # 模型名称

model = ChatOpenAI(
    model=MODEL_NAME,
    api_key=API_KEY,
    base_url=BASE_URL,
)
```

要点 ✨：

- Model 是 Agent 的大脑 🧠
- 必须选用支持 **Tool Calling** 的模型
- 示例使用硅基流动的 `Qwen3-8B`，也兼容其他 OpenAI 协议服务
- 录屏前请把 `API_KEY` 替换为占位字符

## 2️⃣ 准备 Tool — `tool.py`

```python
from langchain.tools import tool

@tool
def get_weather(location: str) -> str:
    """
    查询指定城市的当前天气。

    Args:
        location (str): 城市名称
    """
    return f"{location}，查询成功，当前天气为晴转多云，温度为 25°C，体感温度为 27°C。"
```

要点 ✨：

- Tool 给 Model 增加外部能力 🛠️
- 函数文档字符串会作为工具描述（docstring → tool description）
- 这里固定返回字符串，演示时结果稳定可控

## 3️⃣ 准备 Prompt — `prompt.py`

```python
SYSTEM_PROMPT = """
你是一个可靠的天气助手，当用户询问天气时，你需要通过工具来获取天气信息，并告知用户。
"""
```

Prompt 只负责定义 **角色、回答风格、工具使用规则**，不提供任何查询能力。

## 4️⃣ 准备 Memory — `memory.py`

```python
from langgraph.checkpoint.memory import InMemorySaver

checkpoint = InMemorySaver()
```

要点 ✨：

- `InMemorySaver` 把每个 `thread_id` 的对话历史存到内存
- 相同 `thread_id` 共享上下文，不同 `thread_id` 互相隔离
- 进程退出后数据会丢失，仅适合本地演示

## 5️⃣ 准备结构化输出 — `schema.py`

```python
from pydantic import BaseModel, Field

class Weather(BaseModel):
    city: str = Field(..., description="城市名称")
    temperature: float = Field(..., description="温度，单位为摄氏度")
    condition: str = Field(..., description="天气状况，例如晴天、雨天等")
```

把 Pydantic 模型交给 `create_agent` 之后，模型最终回答会受字段约束，方便后续程序消费。

## 6️⃣ 组装并运行 Agent — `main.py`

```python
from langchain.agents import create_agent
from model import model
from prompt import SYSTEM_PROMPT
from tool import get_weather
from memory import checkpoint
from schema import Weather

agent = create_agent(
    model=model,                # Model
    system_prompt=SYSTEM_PROMPT,  # 系统提示词
    tools=[get_weather],          # 工具列表
    checkpointer=checkpoint,      # 检查点
)

def invoke_agent(input: str):
    """阻塞执行 agent，打印完整结果。"""
    result = agent.invoke(
        {"messages": input},
        config={"configurable": {"thread_id": "test_1"}},
    )
    print(result)

def stream_agent(input: str):
    """流式执行 agent，按执行步骤打印中间状态。"""
    for result in agent.stream(
        {"messages": input},
        config={"configurable": {"thread_id": "test_1"}},
    ):
        print(result)

if __name__ == "__main__":
    invoke_agent("请给我一个北京的天气预报")
```

核心公式 ✨：

```text
Model + Prompt + Tool + Checkpointer → create_agent → Agent
```

Agent 的运行过程 🔁：

```text
用户问题 → Model 判断 → Tool 执行 → Model 组织最终回答
```

## 7️⃣ 运行

在项目根目录执行：

```powershell
python main.py
```

阻塞调用会一次性打印完整结果；如果想看分步流式过程，把 `main()` 末尾改成调用 `stream_agent(...)` 即可。

## 🎬 视频节奏建议

| 章节 | 建议时长 |
| --- | ---: |
| 环境与依赖 | 1 分钟 |
| Model | 1.5 分钟 |
| Tool | 2 分钟 |
| Prompt | 1 分钟 |
| Memory (Checkpointer) | 2 分钟 |
| 结构化输出 | 1.5 分钟 |
| create_agent 组装 | 1 分钟 |
| invoke / stream | 2 分钟 |
| 总结 | 30 秒 |
