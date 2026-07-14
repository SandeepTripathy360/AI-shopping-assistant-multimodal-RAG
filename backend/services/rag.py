from urllib import response

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from backend.services.memory import ConversationMemory

from backend.services.query_processor import QueryProcessor
from backend.services.retriever import ProductRetriever
from backend.services.image_query import ImageQueryProcessor
from backend.services.intent_classifier import IntentClassifier
from backend.services.result_operations import ResultOperations


class ShoppingRAG:

    def __init__(
        self,
        api_key,
        persist_directory,
        collection_name
    ):
        self.memory = ConversationMemory()
        self.query_processor = QueryProcessor(api_key)
        self.image_processor = ImageQueryProcessor(api_key)
        self.last_filters = None
        self.last_results = []
        self.intent_classifier = IntentClassifier(api_key)
        self.result_operations = ResultOperations()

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
You are an AI Shopping Assistant.

Your job is to answer shopping-related questions using ONLY the retrieved product information.

If the user asks a question unrelated to shopping, answer it normally.

-------------------------
Previous Conversation
-------------------------

{history}

-------------------------
Current User Question
-------------------------

{question}

-------------------------
Retrieved Products
-------------------------

{context}

-------------------------
Instructions
-------------------------

1. Use ONLY the retrieved products to answer shopping-related questions.

2. If the answer cannot be found in the retrieved products, clearly say so.

3. If the user asks to:
   - show products
   - list products
   - search products
   - suggest products

   then:

   • List ONLY the retrieved products.
   • Keep EXACTLY the same order as the retrieved products.
   • Number them as:
        Product 1
        Product 2
        Product 3
        ...
   • For each product include:
        - Product Name
        - Brand
        - Price
        - Rating
        - Key Features
        - Availability (if available)

4. NEVER:
   - reorder products
   - rank products
   - choose the best product
   - recommend products

   unless the user EXPLICITLY asks for a recommendation.

5. If the user later refers to:
   - Product 1
   - Product 2
   - first product
   - second product
   - third product
   - last product

   use the previously retrieved products to answer.

6. If the user explicitly asks:
   - Which one do you recommend?
   - Which is the best?
   - Which should I buy?
   - Which one is better?

   then recommend ONLY from the retrieved products and clearly explain why.

7. Never invent products that are not present in the retrieved products.

8. Use the previous conversation whenever the current question depends on it.

9. Keep responses clear, concise and well formatted.
"""
        )
    def get_reference_result(self, question):

        question = question.lower()

        mapping = {
            "first": 0,
            "1st": 0,

            "second": 1,
            "2nd": 1,

            "third": 2,
            "3rd": 2,

            "fourth": 3,
            "4th": 3,

            "fifth": 4,
            "5th": 4,

            "last": -1
        }

        for word, index in mapping.items():

            if word in question:

                if len(self.last_results) == 0:
                    return None

                try:
                    return [self.last_results[index]]

                except IndexError:
                    return None

        return None
    def ask(self, question):
            intent = self.intent_classifier.classify(question)

            print("Intent:", intent)

            if "general" in intent.lower():

                response = self.llm.invoke(
    f"""
You are a friendly AI Shopping Assistant.

If the user asks general questions unrelated to shopping,
answer them normally and helpfully.

Question:
{question}
"""
)

                self.memory.add_user_message(question)
                self.memory.add_ai_message(response.content)

                return response.content
            parsed = self.query_processor.process(question)

# If QueryProcessor doesn't return a semantic query,
# reuse the previous one or fall back to the user's question.
            if not parsed.get("query"):

                if (
                    self.last_filters is not None
                    and self.last_filters.get("query") is not None
                ):

                    parsed["query"] = self.last_filters["query"]

                else:

                    parsed["query"] = question


            if self.last_filters is not None:

                for key, value in self.last_filters.items():

                    if key == "query":

                        if parsed["query"] in ["products", "similar products"]:

                            parsed["query"] = value

                    elif parsed.get(key) is None:

                        parsed[key] = value

            print(parsed)
            print("=" * 60)
            print("PARSED QUERY")
            print(parsed)
            print("=" * 60)
            self.last_filters = {}

            for key, value in parsed.items():

                if value is not None and value not in ["products", "similar products"]:

                    self.last_filters[key] = value
            reference_results = self.get_reference_result(question)
            question_lower = question.lower()
            if (
                "highest rating" in question_lower
                or "best rating" in question_lower
                or "maximum rating" in question_lower
            ):

                results = self.result_operations.highest_rating(
                    self.last_results
                )
            elif (
                "cheapest" in question_lower
                or "lowest price" in question_lower
                or "most affordable" in question_lower
            ):

                results = self.result_operations.lowest_price(
                    self.last_results
                )
            elif (
                "most expensive" in question_lower
                or "highest price" in question_lower
                or "costliest" in question_lower
            ):

                results = self.result_operations.highest_price(
                    self.last_results
                )

            elif reference_results is not None:

                results = reference_results

            else:

                results = self.retriever.search(
                    query=parsed["query"],
                    filters=parsed,
                    k=5
                )

                self.last_results = results

            context = ""

            for index, (doc, score) in enumerate(results, start=1):

                context += f"""

        ========================
        Product {index}
        ========================

        {doc.page_content}

        """ 
            history = self.memory.get_history()
            chain = self.prompt | self.llm
            response = chain.invoke({

                "question": question,

                "context": context,
                "history": history

            })
            self.memory.add_user_message(question)
            self.memory.add_ai_message(response.content)
            return response.content
    
    def ask_with_image(
    self,
    image_path,
    question=""
):

        image_info = self.image_processor.process(
            image_path,
            question
        )
        if question.strip():

            intent = self.intent_classifier.classify(question)

            if "general" in intent.lower():

                response = self.llm.invoke(
                    f"""
        The user uploaded an image, but their question is unrelated to shopping.

        Answer only the user's question normally.

        Question:
        {question}
        """
                )

                self.memory.add_user_message(question)
                self.memory.add_ai_message(response.content)

                return response.content

        parsed = self.query_processor.process(

            f"""
    Image Description:

    {image_info["image_description"]}

    User Question:

    {image_info["question"]}
    """
        )
        # Merge previous filters
        if self.last_filters is not None:

            for key, value in self.last_filters.items():

                if key != "query" and parsed.get(key) is None:

                    parsed[key] = value
        # IMPORTANT
        # Use image description as semantic search query

        parsed["query"] = image_info["image_description"]

        print(parsed)
        self.last_filters = {}

        for key, value in parsed.items():

            if key != "query" and value is not None:

                self.last_filters[key] = value
        reference_words = [
            "first",
            "second",
            "third",
            "fourth",
            "fifth",
            "last",
            "recommendation",
            "recommended",
            "this product",
            "that product",
            "this one",
            "that one",
            "it"
        ]
        is_reference = any(
            word in question.lower()
            for word in reference_words
        )


        reference_results = self.get_reference_result(question)

        if reference_results is not None:

            print("Using previous recommendation")

            results = reference_results

        else:

            results = self.retriever.search(
                query=parsed["query"],
                filters=parsed,
                k=5
            )

            self.last_results = results

        context = ""

        for index, (doc, score) in enumerate(results, start=1):

            context += f"""

    =====================
    Product {index}
    =====================

    {doc.page_content}

    """
        history = self.memory.get_history()
        chain = self.prompt | self.llm
        response = chain.invoke({
            "history": history,
            "question": question,
            "context": context,

        })
        user_message = f"""
[IMAGE SEARCH]

Image Description:
{image_info["image_description"]}

Question:
{question}
"""

        self.memory.add_user_message(user_message)

        self.memory.add_ai_message(response.content)

        return response.content