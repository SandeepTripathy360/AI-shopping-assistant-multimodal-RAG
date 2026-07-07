import json

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
import re
import json


class QueryProcessor:

    def __init__(self, api_key):

        self.llm = ChatGoogleGenerativeAI(

            model="gemini-2.5-flash",

            google_api_key=api_key,

            temperature=0

        )

        self.prompt = ChatPromptTemplate.from_template(

"""
You are an intelligent query parser for an AI shopping assistant.

Your job is to convert the user's shopping query into structured JSON.

Extract:

Extract:

- query
- include_brand
- exclude_brand
- include_category
- exclude_category
- min_price
- max_price
- min_rating



Rules:

1. Return ONLY valid JSON.

2. If a field is missing return null.

3. If the user asks FOR a brand,
put it in include_brand.

4. If the user asks to avoid a brand,
put it in exclude_brand.

5. If the user asks FOR a category,
put it in include_category.

6. If the user asks to avoid a category,
put it in exclude_category.

7. Remove filters from the semantic query.

8. Keep only the search intent inside "query".

Valid categories are:

Polos
T-Shirts
Shirts
Jeans
Shoes
Sneakers

Always use these exact category names.

Example 1

User:
Show me Nike polo shirts under $40 with at least 4.5 stars

Output:

{{
    "query":"comfortable polo shirt",
    "brand":"Nike",
    "category":"Polos",
    "min_price":null,
    "max_price":40,
    "min_rating":4.5
}}

Example 2

User:

Show me Adidas shoes above $80

Output:

{{
    "query":"shoes",
    "brand":"Adidas",
    "category":"Shoes",
    "min_price":80,
    "max_price":null,
    "min_rating":null
}}

User Query:

{query}
"""
        )

    def process(self, query):

        chain = self.prompt | self.llm

        response = chain.invoke(
            {
                "query": query
            }
        )

        content = response.content.strip()

        # Remove Markdown code fences
        content = re.sub(r"^```json\s*", "", content)
        content = re.sub(r"^```\s*", "", content)
        content = re.sub(r"\s*```$", "", content)

        result = json.loads(content)

        return result