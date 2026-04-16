import os
from langchain_ibm import WatsonxLLM
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams


def get_llm():
    model_id = "mistralai/mistral-small-3-1-24b-instruct-2503"

    parameters = {
        GenParams.MAX_NEW_TOKENS: 256,
        GenParams.TEMPERATURE: 0.5,
    }

    url = os.environ.get("WATSONX_URL")
    apikey = os.environ.get("WATSONX_APIKEY")
    project_id = os.environ.get("WATSONX_PROJECT_ID")

    print("URL:", url)
    print("APIKEY:", apikey)
    print("PROJECT:", project_id)

    llm = WatsonxLLM(
        model_id=model_id,
        url=url,
        apikey=apikey,
        project_id=project_id,
        params=parameters,
    )

    return llm