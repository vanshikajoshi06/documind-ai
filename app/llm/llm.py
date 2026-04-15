from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_ibm import WatsonxLLM
from dotenv import load_dotenv
import os

load_dotenv()


def get_llm():
    model_id = "mistralai/mistral-small-3-1-24b-instruct-2503"

    parameters = {
        GenParams.MAX_NEW_TOKENS: 256,
        GenParams.TEMPERATURE: 0.5,
    }

    llm = WatsonxLLM(
        model_id=model_id,
        url=os.getenv("IBM_URL"),
        project_id=os.getenv("IBM_PROJECT_ID"),
        apikey=os.getenv("IBM_API_KEY"),
        params=parameters,
    )

    return llm