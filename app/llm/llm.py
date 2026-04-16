import os
from langchain_ibm import WatsonxLLM
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams


def get_llm():
    model_id = "mistralai/mistral-small-3-1-24b-instruct-2503"

    parameters = {
        GenParams.MAX_NEW_TOKENS: 256,
        GenParams.TEMPERATURE: 0.5,
    }

    url = os.environ.get("https://eu-de.ml.cloud.ibm.com")
    apikey = os.environ.get("CcIhRT-I9xoCL1M-iQssLr3FgILtFuD227S2W263YFEC")
    project_id = os.environ.get("39858c2f-7bcb-40fc-944e-25269e6bcfc4")

    # 🔥 DEBUG PRINT (IMPORTANT)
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