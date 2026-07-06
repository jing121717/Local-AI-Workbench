import json
from typing import Callable

import requests


class ApiClient:
    def __init__(self, base_url: str, token: str = "") -> None:
        self.base_url = base_url.rstrip("/")
        self.token = token

    @property
    def headers(self) -> dict:
        headers = {}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers

    def login(self, username: str, password: str) -> str:
        response = requests.post(
            f"{self.base_url}/api/v1/auth/login",
            json={"username": username, "password": password},
            timeout=20,
        )
        response.raise_for_status()
        token = response.json()["access_token"]
        self.token = token
        return token

    def list_documents(self) -> list[dict]:
        response = requests.get(f"{self.base_url}/api/v1/knowledge/documents", headers=self.headers, timeout=20)
        response.raise_for_status()
        return response.json()

    def upload_pdf(self, file_path: str) -> dict:
        with open(file_path, "rb") as file:
            response = requests.post(
                f"{self.base_url}/api/v1/knowledge/upload",
                headers=self.headers,
                files={"file": (file_path.split("\\")[-1], file, "application/pdf")},
                timeout=120,
            )
        response.raise_for_status()
        return response.json()

    def stream_chat(self, session_id: int | None, message: str, on_token: Callable[[str], None]) -> dict:
        response = requests.post(
            f"{self.base_url}/api/v1/chat/stream",
            headers={**self.headers, "Content-Type": "application/json"},
            data=json.dumps({"session_id": session_id, "message": message}),
            stream=True,
            timeout=120,
        )
        response.raise_for_status()
        meta = {"session_id": session_id, "sources": []}
        current_event = "message"
        for raw_line in response.iter_lines(decode_unicode=True):
            if not raw_line:
                continue
            if raw_line.startswith("event:"):
                current_event = raw_line.replace("event:", "", 1).strip()
            elif raw_line.startswith("data:"):
                payload = json.loads(raw_line.replace("data:", "", 1).strip())
                if current_event == "token":
                    on_token(payload.get("content", ""))
                elif current_event == "metadata":
                    meta.update(payload)
                elif current_event == "sources":
                    meta["sources"] = payload.get("sources", [])
        return meta
