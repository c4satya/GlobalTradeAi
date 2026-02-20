from langchain.chains import RetrievalQA
from langchain.vectorstores import FAISS
from langchain.llms import OpenAI

class TradeCopilot:

    def __init__(self):
        self.llm = OpenAI()
        self.vectorstore = FAISS.load_local("trade_docs_index", self.llm)

    def ask(self, question):
        qa = RetrievalQA.from_chain_type(
            llm=self.llm,
            retriever=self.vectorstore.as_retriever()
        )
        return qa.run(question)
