from langchain_ollama import ChatOllama
from langchain.tools import tool
from langchain.messages import ToolMessage
from pydantic import BaseModel, Field
from langgraph.graph import StateGraph, START, END, MessagesState
from langgraph.checkpoint.memory import InMemorySaver


model = ChatOllama(model="qwen3.5:9b", base_url="http://192.168.1.105:11434")


class GetWeatherInput(BaseModel):
    city: str = Field(description="城市名称")


class AddInput(BaseModel):
    a: int = Field(description="第一个数")
    b: int = Field(description="第二个数")


@tool(args_schema=GetWeatherInput)
def get_weather(city) -> str:
    """获取城市天气"""
    return f"The weather in {city} is sunny."


@tool(args_schema=AddInput)
def add(a, b) -> int:
    """相加"""
    return a + b


tool_list = [get_weather, add]
tool_map = {t.name: t for t in tool_list}
model_with_tools = model.bind_tools(tool_list)


def agent(state: MessagesState) -> dict:
    res = model_with_tools.invoke(state["messages"])
    return {"messages": [res]}


def tools(state: MessagesState) -> dict:
    results = []
    for call in state["messages"][-1].tool_calls:
        output = tool_map[call["name"]].invoke(call["args"])
        results.append(ToolMessage(content=str(output), tool_call_id=call["id"]))
    return {"messages": results}


def cond_edge(state: MessagesState) -> str:
    if state["messages"][-1].tool_calls:
        return "tools"
    return END


graph = StateGraph(MessagesState)
graph.add_node("agent", agent)
graph.add_node("tools", tools)
graph.add_edge(START, "agent")
graph.add_conditional_edges("agent", cond_edge, ["tools", END])
graph.add_edge("tools", "agent")

checkpoint = InMemorySaver()
app = graph.compile(checkpointer=checkpoint)


while True:
    user_input = input("请输入你的问题: ")
    if user_input == "exit":
        break
    res = app.invoke({"messages": [("user", user_input)]}, {"configurable": {"thread_id": "1"}})
    print(res["messages"][-1].content)
