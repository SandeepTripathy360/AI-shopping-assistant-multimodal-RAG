from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate

from services.query_processor import QueryProcessor
from services.retriever import ProductRetriever


class ShoppingRAG:

    def __init__(
        self,
        api_key,
        persist_directory,
        collection_name
    ):

        self.query_processor = QueryProcessor(api_key)

        self.retriever = ProductRetriever(
            persist_directory,
            collection_name
        )

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=api_key,
            temperature=0.3
        )

        self.prompt = ChatPromptTemplate.from_template(
"""
You are an AI shopping assistant.

Use ONLY the retrieved product information to answer the user's question.

If the answer cannot be found in the retrieved products, clearly say so.

User Question:

{question}

Retrieved Products:

{context}

Provide:
1. A direct answer.
2. Recommend the best product(s).
3. Explain why.
4. Mention important details like price, rating and features whenever relevant.
"""
        )
    def ask(self, question):

            parsed = self.query_processor.process(question)

            results = self.retriever.search(
                query=parsed["query"],
                filters=parsed,
                k=5
            )

            context = ""

            for index, (doc, score) in enumerate(results, start=1):

                context += f"""

        ========================
        Product {index}
        ========================

        {doc.page_content}

        """
            chain = self.prompt | self.llm

            response = chain.invoke({

                "question": question,

                "context": context

            })

            return response.content