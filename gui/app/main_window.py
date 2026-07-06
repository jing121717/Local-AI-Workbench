from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtGui import QTextCursor
from PySide6.QtWidgets import (
    QFileDialog,
    QFormLayout,
    QLabel,
    QLineEdit,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QSplitter,
    QTabWidget,
    QTextBrowser,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)

from gui.app.api_client import ApiClient
from gui.app.cache import LocalCache
from gui.app.workers import ChatWorker, UploadWorker


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Local AI Workbench Desktop")
        self.resize(1360, 860)

        self.cache = LocalCache()
        self.api_client = ApiClient(self.cache.get_setting("base_url", "http://127.0.0.1:8000"))
        self.api_client.token = self.cache.get_setting("token", "")
        self.current_session_id = 1

        tabs = QTabWidget()
        tabs.addTab(self._build_chat_tab(), "对话")
        tabs.addTab(self._build_knowledge_tab(), "知识库")
        tabs.addTab(self._build_settings_tab(), "设置")
        self.setCentralWidget(tabs)
        self._load_cached_messages()

    def _build_chat_tab(self) -> QWidget:
        widget = QWidget()
        splitter = QSplitter(Qt.Horizontal)

        left = QWidget()
        left_layout = QVBoxLayout(left)
        self.session_list = QListWidget()
        self.session_list.addItem("默认会话")
        left_layout.addWidget(QLabel("本地会话"))
        left_layout.addWidget(self.session_list)

        right = QWidget()
        right_layout = QVBoxLayout(right)
        self.chat_browser = QTextBrowser()
        self.chat_input = QTextEdit()
        self.chat_input.setPlaceholderText("请输入消息，支持在线 SSE 对话与离线本地回答。")
        send_button = QPushButton("发送消息")
        send_button.clicked.connect(self.send_message)
        right_layout.addWidget(self.chat_browser)
        right_layout.addWidget(self.chat_input)
        right_layout.addWidget(send_button)

        splitter.addWidget(left)
        splitter.addWidget(right)
        splitter.setSizes([280, 900])

        layout = QVBoxLayout(widget)
        layout.addWidget(splitter)
        return widget

    def _build_knowledge_tab(self) -> QWidget:
        widget = QWidget()
        layout = QVBoxLayout(widget)
        self.knowledge_list = QListWidget()
        upload_button = QPushButton("导入 PDF 到知识库")
        upload_button.clicked.connect(self.upload_pdf)
        layout.addWidget(QLabel("知识库文档"))
        layout.addWidget(self.knowledge_list)
        layout.addWidget(upload_button)
        self.refresh_knowledge_list()
        return widget

    def _build_settings_tab(self) -> QWidget:
        widget = QWidget()
        layout = QFormLayout(widget)

        self.base_url_input = QLineEdit(self.cache.get_setting("base_url", "http://127.0.0.1:8000"))
        self.username_input = QLineEdit(self.cache.get_setting("username", "admin"))
        self.password_input = QLineEdit(self.cache.get_setting("password", "Admin@123456"))
        self.password_input.setEchoMode(QLineEdit.Password)
        self.offline_input = QLineEdit(self.cache.get_setting("offline_mode", "false"))

        login_button = QPushButton("登录并保存")
        login_button.clicked.connect(self.handle_login)

        layout.addRow("后端地址", self.base_url_input)
        layout.addRow("用户名", self.username_input)
        layout.addRow("密码", self.password_input)
        layout.addRow("离线模式(true/false)", self.offline_input)
        layout.addRow(login_button)
        return widget

    def _load_cached_messages(self) -> None:
        self.chat_browser.clear()
        for role, content in self.cache.list_messages(self.current_session_id):
            self._append_message(role, content)

    def _append_message(self, role: str, content: str) -> None:
        color = "#5da9ff" if role == "user" else "#5eead4"
        self.chat_browser.append(f"<b style='color:{color}'>{role}</b><br>{content}<br><br>")

    def refresh_knowledge_list(self) -> None:
        self.knowledge_list.clear()
        for title, content in self.cache.list_documents():
            item = QListWidgetItem(f"{title} | {content[:80]}")
            self.knowledge_list.addItem(item)

    def send_message(self) -> None:
        message = self.chat_input.toPlainText().strip()
        if not message:
            return
        self.chat_input.clear()
        self._append_message("user", message)
        self.chat_browser.append("<b style='color:#5eead4'>assistant</b><br>")
        offline_enabled = self.offline_input.text().strip().lower() == "true"
        self.worker = ChatWorker(
            api_client=self.api_client,
            cache=self.cache,
            offline_enabled=offline_enabled,
            session_id=self.current_session_id,
            message=message,
        )
        self._assistant_buffer = ""
        self.worker.token_received.connect(self._handle_stream_token)
        self.worker.finished_message.connect(self._handle_stream_finished)
        self.worker.failed.connect(lambda msg: QMessageBox.critical(self, "错误", msg))
        self.worker.start()

    def _handle_stream_token(self, text: str) -> None:
        self._assistant_buffer += text
        cursor = self.chat_browser.textCursor()
        cursor.movePosition(QTextCursor.End)
        self.chat_browser.setTextCursor(cursor)
        self.chat_browser.insertHtml(text.replace("\n", "<br>"))

    def _handle_stream_finished(self, meta: dict) -> None:
        self.chat_browser.append("<br><br>")
        self.refresh_knowledge_list()
        if meta.get("sources"):
            QMessageBox.information(self, "召回结果", f"本次召回片段数：{len(meta['sources'])}")

    def upload_pdf(self) -> None:
        file_path, _ = QFileDialog.getOpenFileName(self, "选择 PDF 文件", str(Path.home()), "PDF Files (*.pdf)")
        if not file_path:
            return
        offline_enabled = self.offline_input.text().strip().lower() == "true"
        self.upload_worker = UploadWorker(self.api_client, self.cache, offline_enabled, file_path)
        self.upload_worker.succeeded.connect(self._handle_upload_success)
        self.upload_worker.failed.connect(lambda msg: QMessageBox.critical(self, "上传失败", msg))
        self.upload_worker.start()

    def _handle_upload_success(self, result: dict) -> None:
        self.refresh_knowledge_list()
        QMessageBox.information(self, "完成", f"文档处理成功：{result.get('title', 'PDF')}")

    def handle_login(self) -> None:
        self.api_client.base_url = self.base_url_input.text().strip()
        self.cache.set_setting("base_url", self.api_client.base_url)
        self.cache.set_setting("username", self.username_input.text().strip())
        self.cache.set_setting("password", self.password_input.text().strip())
        self.cache.set_setting("offline_mode", self.offline_input.text().strip().lower())
        try:
            token = self.api_client.login(self.username_input.text().strip(), self.password_input.text().strip())
            self.cache.set_setting("token", token)
            QMessageBox.information(self, "登录成功", "JWT 已保存到本地缓存。")
        except Exception as exc:
            QMessageBox.warning(self, "登录失败", f"无法连接在线服务，将继续支持离线模式。\n\n{exc}")
