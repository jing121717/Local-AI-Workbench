from pathlib import Path

from PySide6.QtCore import QThread, Signal
from pypdf import PdfReader

from gui.app.api_client import ApiClient
from gui.app.cache import LocalCache
from gui.app.offline_service import OfflineService


class ChatWorker(QThread):
    token_received = Signal(str)
    finished_message = Signal(dict)
    failed = Signal(str)

    def __init__(
        self,
        api_client: ApiClient,
        cache: LocalCache,
        offline_enabled: bool,
        session_id: int | None,
        message: str,
    ) -> None:
        super().__init__()
        self.api_client = api_client
        self.cache = cache
        self.offline_enabled = offline_enabled
        self.session_id = session_id or 1
        self.message = message

    def run(self) -> None:
        try:
            self.cache.save_message(self.session_id, "user", self.message)
            if self.offline_enabled:
                answer = OfflineService(self.cache).answer(self.message)
                self.token_received.emit(answer)
                self.cache.save_message(self.session_id, "assistant", answer)
                self.finished_message.emit({"session_id": self.session_id, "sources": []})
                return

            buffer = []

            def on_token(text: str) -> None:
                buffer.append(text)
                self.token_received.emit(text)

            meta = self.api_client.stream_chat(self.session_id, self.message, on_token)
            self.cache.save_message(self.session_id, "assistant", "".join(buffer))
            self.finished_message.emit(meta)
        except Exception as exc:
            self.failed.emit(str(exc))


class UploadWorker(QThread):
    succeeded = Signal(dict)
    failed = Signal(str)

    def __init__(self, api_client: ApiClient, cache: LocalCache, offline_enabled: bool, file_path: str) -> None:
        super().__init__()
        self.api_client = api_client
        self.cache = cache
        self.offline_enabled = offline_enabled
        self.file_path = file_path

    def run(self) -> None:
        try:
            text = ""
            reader = PdfReader(self.file_path)
            for page in reader.pages:
                text += page.extract_text() or ""
            self.cache.cache_document(Path(self.file_path).stem, text[:5000])
            if self.offline_enabled:
                self.succeeded.emit({"title": Path(self.file_path).stem, "status": "offline_cached"})
                return
            result = self.api_client.upload_pdf(self.file_path)
            self.succeeded.emit(result)
        except Exception as exc:
            self.failed.emit(str(exc))
