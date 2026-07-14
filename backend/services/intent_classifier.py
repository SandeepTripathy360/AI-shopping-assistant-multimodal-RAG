from langchain_google_genai import ChatGoogleGenerativeAI


class IntentClassifier:

    def __init__(self, api_key):

        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=api_key,
            temperature=0
        )

    def classify(self, question):

        prompt = f"""
You are an intent classifier.

Return ONLY one word.

shopping
general

Examples:

Recommend Nike shoes
shopping

Show polo shirts
shopping

Only under $30
shopping

Which one has the best rating?
shopping

Show cheaper ones
shopping

Find similar products
shopping

2+2
general

Hello
general

Explain operating systems
general

Write a Python program
general

Shopping includes:
- product recommendations
- prices
- brands
- shopping
- clothes
- shoes
- image product search
- product comparison

General includes:
- greetings
- math
- programming
- history
- science
- explanations
- coding
- casual conversation

Question:
{question}
"""

        return self.llm.invoke(prompt).content.strip().lower()