from app.llm.llm import get_llm


def route_query(query):
    llm = get_llm()

    prompt = f"""
    Decide what type of query this is:

    Query: {query}

    Options:
    - "math" → if it involves numbers/calculations
    - "rag" → if it is about document/PDF
    - "general" → normal question

    Answer ONLY one word: math / rag / general
    """

    response = llm.invoke(prompt)
    return response.lower().strip()