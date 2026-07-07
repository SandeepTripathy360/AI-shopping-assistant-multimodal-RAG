from config import GOOGLE_API_KEY

from services.query_processor import QueryProcessor


processor = QueryProcessor(

    GOOGLE_API_KEY

)

result = processor.process(

    "Show me Nike polo shirts under $35 having at least 4.5 stars"

)

print(result)