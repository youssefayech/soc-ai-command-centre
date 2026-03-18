from fastapi import FastAPI
from backend.connectors.wazuh_connector import WazuhConnector

app = FastAPI()

wazuh = WazuhConnector()


@app.get("/")
def root():
    return {"message": "PFE SIEM Agent backend is running 🚀"}


@app.get("/wazuh/status")
def wazuh_status():
    return wazuh.get_manager_status()


@app.get("/wazuh/agents")
def wazuh_agents():
    return wazuh.list_agents()






from fastapi import FastAPI
from pydantic import BaseModel
from backend.agent import handle_question

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_ai(q: Question):
    return handle_question(q.question)