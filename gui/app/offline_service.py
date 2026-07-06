from gui.app.cache import LocalCache


class OfflineService:
    def __init__(self, cache: LocalCache) -> None:
        self.cache = cache

    def answer(self, question: str) -> str:
        docs = self.cache.list_documents()
        if not docs:
            return "当前处于离线模式，但本地尚未缓存知识库文档。请先导入 PDF 或连接后端。"
        joined = "\n\n".join([f"标题：{title}\n内容：{content[:500]}" for title, content in docs[:3]])
        return (
            "以下是基于本地缓存知识片段生成的离线回答。\n\n"
            f"问题：{question}\n\n"
            f"参考资料：\n{joined}"
        )
