from backend.connectors.wazuh_connector import WazuhConnector

wazuh = WazuhConnector()


def handle_question(question: str):
    question = question.lower()

    if "status" in question:
        return wazuh.get_manager_status()

    elif "agent" in question:
        return wazuh.list_agents()

    else:
        return {"message": "I don't understand the question"}