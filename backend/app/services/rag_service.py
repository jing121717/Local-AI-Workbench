import logging
import time

from backend.app.core.config import settings


logger = logging.getLogger(__name__)


class RagService:
    def __init__(self) -> None:
        self._llm = None
        self._embeddings = None
        self._text_splitter = None

    def _get_text_splitter(self):
        if self._text_splitter is None:
            try:
                from langchain.text_splitter import RecursiveCharacterTextSplitter
                self._text_splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=120)
            except Exception as exc:
                logger.warning("文本分割器加载失败：%s", exc)
                self._text_splitter = None
        return self._text_splitter

    def _load_embeddings(self):
        if self._embeddings is not None:
            return self._embeddings
        try:
            from langchain_huggingface import HuggingFaceEmbeddings

            self._embeddings = HuggingFaceEmbeddings(
                model_name=settings.embedding_model_name,
                model_kwargs={"device": settings.model_device},
            )
        except Exception as exc:
            logger.warning("向量模型加载失败，改用占位模式：%s", exc)
            self._embeddings = None
        return self._embeddings

    def _load_llm(self):
        if self._llm is not None:
            return self._llm
        try:
            from langchain_huggingface import HuggingFacePipeline
            from transformers import AutoModelForCausalLM, AutoTokenizer, pipeline

            tokenizer = AutoTokenizer.from_pretrained(settings.qwen_model_name, trust_remote_code=True)
            model = AutoModelForCausalLM.from_pretrained(
                settings.qwen_model_name,
                trust_remote_code=True,
            )
            generator = pipeline(
                "text-generation",
                model=model,
                tokenizer=tokenizer,
                max_new_tokens=512,
                temperature=0.3,
            )
            self._llm = HuggingFacePipeline(pipeline=generator)
        except Exception as exc:
            logger.warning("Qwen 模型加载失败，使用回退回答：%s", exc)
            self._llm = None
        return self._llm

    def _vector_store(self, user_id: int):
        embeddings = self._load_embeddings()
        if embeddings is None:
            return None
        try:
            from langchain_community.vectorstores import Chroma
            return Chroma(
                collection_name=f"user_{user_id}_knowledge",
                persist_directory=str(settings.vector_path),
                embedding_function=embeddings,
            )
        except Exception as exc:
            logger.warning("向量数据库加载失败：%s", exc)
            return None

    def index_document(self, user_id: int, document_id: int, text: str, title: str) -> None:
        store = self._vector_store(user_id)
        if store is None:
            return
        text_splitter = self._get_text_splitter()
        if text_splitter is None:
            return
        chunks = text_splitter.split_text(text)
        metadatas = [{"document_id": document_id, "title": title, "chunk": idx} for idx, _ in enumerate(chunks)]
        ids = [f"{document_id}-{idx}" for idx, _ in enumerate(chunks)]
        store.add_texts(chunks, metadatas=metadatas, ids=ids)

    def retrieve_context(self, user_id: int, question: str) -> tuple[str, list[dict]]:
        store = self._vector_store(user_id)
        if store is None:
            return "", []
        try:
            docs = store.similarity_search(question, k=4)
            context = "\n\n".join(doc.page_content for doc in docs)
            sources = [doc.metadata for doc in docs]
            return context, sources
        except Exception as exc:
            logger.warning("检索上下文失败：%s", exc)
            return "", []

    def answer(self, user_id: int, question: str) -> tuple[str, list[dict]]:
        context, sources = self.retrieve_context(user_id, question)
        try:
            from langchain.prompts import PromptTemplate
            prompt = PromptTemplate.from_template(
                "你是本地 AI 工作台中的知识库助手。\n"
                "请结合上下文进行中文回答。若上下文不足，请明确说明。\n\n"
                "上下文：\n{context}\n\n"
                "问题：{question}\n\n"
                "回答："
            )
            llm = self._load_llm()
            if llm is None:
                raise ValueError("LLM not available")
            answer = llm.invoke(prompt.format(context=context, question=question))
            return str(answer), sources
        except Exception as exc:
            logger.warning("LLM 回答失败，使用回退模式：%s", exc)
            base = context[:500] if context else "当前未检索到可用知识片段。"
            return (
                f"这是回退模式回答。\n\n问题：{question}\n\n参考内容：{base}\n\n"
                "如需真实 Qwen 推理，请先在本机下载模型并确保依赖安装完成。",
                sources,
            )

    def stream_answer(self, user_id: int, question: str):
        answer, sources = self.answer(user_id, question)
        for index in range(0, len(answer), 18):
            yield {"event": "token", "data": {"content": answer[index:index + 18]}}
            time.sleep(0.02)
        yield {"event": "metadata", "data": {"sources": sources}}
        yield {"event": "done", "data": {"success": True}}


rag_service = RagService()
