import os

from langchain_core.documents import Document
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma


class VectorBuilder:

    def __init__(self,persist_directory,collection_name):

        self.embeddings = HuggingFaceEmbeddings(
            model_name="BAAI/bge-small-en-v1.5"
        )
        self.persist_directory = persist_directory
        self.collection_name = collection_name

    def build_documents(self, documents):

        langchain_docs = []
        for item in documents:
            doc = Document(
                page_content=item["document"],
                metadata=item["metadata"]
            )
            langchain_docs.append(doc)
        return langchain_docs
    
    def build_vectorstore(self, documents):

        docs = self.build_documents(documents)
        vectorstore = Chroma.from_documents(
            documents=docs,
            embedding=self.embeddings,
            persist_directory=self.persist_directory,
            collection_name=self.collection_name
        )
        return vectorstore