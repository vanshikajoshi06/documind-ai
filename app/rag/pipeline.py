from dotenv import load_dotenv
load_dotenv()

from langchain_core.prompts import PromptTemplate
from langchain.chains import RetrievalQA

from app.rag.retriever import get_retriever, document_loader
from app.memory.memory import add_to_history
from app.llm.llm import get_llm
from app.agents.router_agent import route_query


# 🔥 IMPROVED RAG PROMPT (BALANCED)
def get_qa_chain(llm, retriever):

    prompt_template = """
    You are a document-based assistant.

    Use ONLY the provided context to answer the question.

    Rules:
    - Do NOT use outside knowledge
    - Do NOT make up answers
    - If answer is partially available, answer based on available info
    - If completely missing, say: "Not found in the document."
    - Keep answer clear and structured

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    PROMPT = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": PROMPT}
    )

    return qa_chain


# 🔁 MAIN FUNCTION
def run_qa(files, query):
    try:
        query_lower = query.lower()

        # 🔥 FORCE RAG if files uploaded
        if files and len(files) > 0:
            route = "rag"
        else:
            route = route_query(query)

        # 🧮 Math
        if "math" in route:
            try:
                return str(eval(query))
            except:
                return "Invalid math expression"

        # 🖼️ OCR TEXT MODE
        if any(word in query_lower for word in ["written", "text", "extract"]):

            all_text = ""
            for file in files:
                docs = document_loader(file)
                for d in docs:
                    all_text += d.page_content + "\n"

            return all_text.replace("\n", " ").strip()

        # 🖼️ OCR EXPLANATION MODE
        if any(word in query_lower for word in ["image", "picture", "explain", "describe"]):

            all_text = ""
            for file in files:
                docs = document_loader(file)
                for d in docs:
                    all_text += d.page_content + "\n"

            all_text = all_text.replace("\n", " ").strip()

            llm = get_llm()

            prompt = f"""
            The following text was extracted from an image:

            {all_text}

            Explain this clearly and accurately.
            """

            return llm.invoke(prompt)

        # 📄 RAG (MAIN MODE 🔥)
        elif "rag" in route:

            llm = get_llm()
            retriever = get_retriever(files)

            qa_chain = get_qa_chain(llm, retriever)

            # 🔥 SMART QUERY ENHANCEMENT
            enhanced_query = f"""
            User question: {query}

            Understand the question carefully.

            - If asking for summary → summarize all documents
            - If asking for key points → extract main points
            - If comparing → compare all uploaded documents
            - Otherwise → answer normally from the documents

            Answer strictly using the provided context.
            """

            answer = qa_chain.run(enhanced_query)

            add_to_history(query, answer)

            return answer

        # 🤖 General LLM (no files)
        else:
            llm = get_llm()
            return llm.invoke(query)

    except Exception as e:
        return f"Error: {str(e)}"