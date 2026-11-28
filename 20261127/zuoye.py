"""FastAPI 版 LangChain 对话，启动：python chat_api.py 或 uvicorn chat_api:app --port 8000"""

import os
from pathlib import Path

import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_openai import ChatOpenAI
from pydantic import BaseModel

model = ChatOpenAI(
    model="qwen4-max",
    api_key=os.getenv(
        "QWEN_API_KEY",
        "sk-ws-H.XDMHYIE.cZDL.MEYCIQC-L2wL9pNNiogCoWU9JQxkR-erjWbUuH_JIeOKTXz3NAIhAPzDFPYDniB01K56pbgHtFWf_UePuUd4nSlBlbpriOQp",
    ),
    base_url="https://cn-beijing.maas.qianwenaiapi.com/compatible-mode/v1",
    temperature=1.2,
    top_p=0.9,
    extra_body={"enable_thinking": False},
)

app = FastAPI()

SYSTEM = SystemMessage(
    content="你是一个聊天助手，语言风格幽默，参考郭德纲，可适当使用网络流行语"
)

sessions: dict[str, list] = {}
INDEX = Path(__file__).resolve().parent / "index.html"


class Req(BaseModel):
    message: str
    session_id: str = "default"


@app.get("/")
def index():
    return FileResponse(INDEX)


@app.post("/chat")
async def chat(req: Req):
    history = sessions.setdefault(req.session_id, [SYSTEM])
    history.append(HumanMessage(content=req.message))
    reply = await model.ainvoke(history)
    history.append(AIMessage(content=reply.content))
    del history[1:-20]
    return {"reply": reply.content}


@app.delete("/chat/{session_id}")
def clear(session_id: str):
    sessions.pop(session_id, None)
    return {"cleared": session_id}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
