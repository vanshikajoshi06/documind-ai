import os
from langchain_ibm import WatsonxEmbeddings
from ibm_watsonx_ai.metanames import EmbedTextParamsMetaNames


def watsonx_embedding():
    embed_params = {
        EmbedTextParamsMetaNames.TRUNCATE_INPUT_TOKENS: 512
    }

    embedding = WatsonxEmbeddings(
        model_id="sentence-transformers/all-MiniLM-L6-v2",
        url=os.environ.get("WATSONX_URL"),
        project_id=os.environ.get("WATSONX_PROJECT_ID"),
        apikey=os.environ.get("WATSONX_APIKEY"),
        params=embed_params,
    )

    return embedding