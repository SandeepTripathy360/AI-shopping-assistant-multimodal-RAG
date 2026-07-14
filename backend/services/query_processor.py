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

Rules:

1. Return ONLY valid JSON.
2. If a field is missing, return null.
3. If the user explicitly asks FOR a brand,
put it in include_brand.
4. If the user explicitly asks to avoid a brand,
put it in exclude_brand.
5. If the user explicitly asks FOR a category,
put it in include_category.
6. If the user explicitly asks to avoid a category,
put it in exclude_category.
7. Never guess or infer a category.
8. Never guess or infer a brand.
9. Remove all filters from the semantic query.
10. Keep only the search intent inside "query".
11. Only populate include_category if the user explicitly mentions a product category.

12. If the user asks only for a brand or only for products, include_category must be null.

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

Example 3

User:

Suggest me shirts

Output:

{{
    "query":"shirts",
    "include_brand":null,
    "exclude_brand":null,
    "include_category":"Shirts",
    "exclude_category":null,
    "min_price":null,
    "max_price":null,
    "min_rating":null
}}

Example 4

User:

Suggest Nike products

Output:

{{
    "query":"products",
    "include_brand":"Nike",
    "exclude_brand":null,
    "include_category":null,
    "exclude_category":null,
    "min_price":null,
    "max_price":null,
    "min_rating":null
}}

Example 5

User:

Suggest polo shirts other than Nike under $30

Output:

{{
    "query":"polo shirts",
    "include_brand":null,
    "exclude_brand":"Nike",
    "include_category":"Polos",
    "exclude_category":null,
    "min_price":null,
    "max_price":30,
    "min_rating":null
}}

Example 6

User:

Show me products under $20

Output:

{{
    "query":"products",
    "include_brand":null,
    "exclude_brand":null,
    "include_category":null,
    "exclude_category":null,
    "min_price":null,
    "max_price":20,
    "min_rating":null
}}

Example 7

User:

Recommend products with at least 4.5 stars

Output:

{{
    "query":"products",
    "include_brand":null,
    "exclude_brand":null,
    "include_category":null,
    "exclude_category":null,
    "min_price":null,
    "max_price":null,
    "min_rating":4.5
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