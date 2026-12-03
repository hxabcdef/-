import sys
from typing import Annotated, TypedDict
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langchain_core.tools import tool
from langchain_ollama import ChatOllama
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from pydantic import BaseModel, Field

sys.stdout.reconfigure(errors="replace")

model = ChatOllama(model="qwen3.5:4b", base_url="http://192.168.5.29:11434")


class WeatherInput(BaseModel):
    city: str = Field(description="城市名称")


class AddInput(BaseModel):
    a: int = Field(description="第一个数")
    b: int = Field(description="第二个数")


@tool(args_schema=WeatherInput)
def get_weather(city: str) -> str:
    """查询城市的天气"""
    return f"{city}今天下雪，气温零下3度"


@tool(args_schema=AddInput)
def add(a: int, b: int) -> int:
    """计算两个数相加"""
    return a + b


tools = [get_weather, add]
model_with_tools = model.bind_tools(tools)


class SubState(TypedDict):
    messages: Annotated[list, add_messages]


def sub_node1(state: SubState):
    res = model_with_tools.invoke(
        [SystemMessage(content="你是天气和算术小助手，需要时调用工具，不要自己编造。")]
        + state["messages"]
    )
    return {"messages": [res]}


def weather_node(state: SubState):
    msgs = []
    for call in state["messages"][-1].tool_calls:
        if call["name"] == "get_weather":
            result = get_weather.invoke(call["args"])
            msgs.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
    return {"messages": msgs}


def add_node(state: SubState):
    msgs = []
    for call in state["messages"][-1].tool_calls:
        if call["name"] == "add":
            result = add.invoke(call["args"])
            msgs.append(ToolMessage(content=str(result), tool_call_id=call["id"]))
    return {"messages": msgs}


def sub_route(state: SubState):
    calls = state["messages"][-1].tool_calls
    if not calls:
        return END
    if calls[0]["name"] == "get_weather":
        return "weather"
    return "add"


sub_graph = StateGraph(SubState)
sub_graph.add_node("node1", sub_node1)
sub_graph.add_node("weather", weather_node)
sub_graph.add_node("add", add_node)
sub_graph.add_edge(START, "node1")
sub_graph.add_conditional_edges("node1", sub_route, ["weather", "add", END])
sub_graph.add_edge("weather", "node1")
sub_graph.add_edge("add", "node1")
sub_graph = sub_graph.compile()


class State(TypedDict):
    messages: Annotated[list, add_messages]
    answer: str
    count: int


def main_node1(state: State):
    count = state["count"] + 1
    return {"count": count}


def main_node2(state: State):
    count = state["count"] + 1
    return {"count": count, "answer": "最终回答：" + state["messages"][-1].content}


main_graph = StateGraph(State)
main_graph.add_node("main_node1", main_node1)
main_graph.add_node("sub_graph", sub_graph)
main_graph.add_node("main_node2", main_node2)
main_graph.add_edge(START, "main_node1")
main_graph.add_edge("main_node1", "sub_graph")
main_graph.add_edge("sub_graph", "main_node2")
main_graph.add_edge("main_node2", END)
main_graph = main_graph.compile()


if __name__ == "__main__":
    result = main_graph.invoke(
        {"messages": [HumanMessage(content="北京今天天气怎么样？")], "answer": "", "count": 0}
    )
    print(result["answer"])
    print("count =", result["count"])

    result = main_graph.invoke(
        {"messages": [HumanMessage(content="帮我计算12加30")], "answer": "", "count": 0}
    )
    print(result["answer"])
    print("count =", result["count"])
