from ibm_watsonx_ai.metanames import EmbedTextParamsMetaNames
from langchain_ibm import WatsonxEmbeddings
from dotenv import load_dotenv
import os

load_dotenv()


def watsonx_embedding():
    embed_params = {
        EmbedTextParamsMetaNames.TRUNCATE_INPUT_TOKENS: 512
    }

    embedding = WatsonxEmbeddings(
    model_id="sentence-transformers/all-MiniLM-L6-v2",
    url=os.getenv("IBM_URL"),
    project_id=os.getenv("IBM_PROJECT_ID"),
    apikey=os.getenv("IBM_API_KEY"),
    params=embed_params,
)

    return embedding