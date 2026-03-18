import requests
from typing import Any, Dict, Optional


class WazuhConnector:
    def __init__(
        self,
        base_url: str = "https://localhost:55000",
        username: str = "wazuh-wui",
        password: str = "MyS3cr37P450r.*-",
        verify_ssl: bool = False,
    ):
        self.base_url = base_url.rstrip("/")
        self.username = username
        self.password = password
        self.verify_ssl = verify_ssl
        self.token: Optional[str] = None

        if not self.verify_ssl:
            requests.packages.urllib3.disable_warnings()

    def authenticate(self) -> str:
        url = f"{self.base_url}/security/user/authenticate?raw=true"
        response = requests.get(
            url,
            auth=(self.username, self.password),
            verify=self.verify_ssl,
            timeout=20,
        )
        response.raise_for_status()
        self.token = response.text.strip()
        return self.token

    def _headers(self) -> Dict[str, str]:
        if not self.token:
            self.authenticate()
        return {
            "Authorization": f"Bearer {self.token}",
            "Content-Type": "application/json",
        }

    def _get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        url = f"{self.base_url}{endpoint}"
        response = requests.get(
            url,
            headers=self._headers(),
            params=params,
            verify=self.verify_ssl,
            timeout=20,
        )
        response.raise_for_status()
        return response.json()

    def get_manager_status(self) -> Dict[str, Any]:
        return self._get("/manager/status")

    def list_agents(self) -> Dict[str, Any]:
        return self._get("/agents")

    def get_agent_by_id(self, agent_id: str) -> Dict[str, Any]:
        return self._get(f"/agents/{agent_id}")

    def get_cluster_status(self) -> Dict[str, Any]:
        return self._get("/cluster/status")

    def get_rules(self, limit: int = 10) -> Dict[str, Any]:
        return self._get("/rules", params={"limit": limit})


if __name__ == "__main__":
    connector = WazuhConnector()

    print("Authenticating...")
    token = connector.authenticate()
    print("Token acquired:", token[:40] + "...")

    print("\nManager status:")
    print(connector.get_manager_status())

    print("\nAgents:")
    print(connector.list_agents())