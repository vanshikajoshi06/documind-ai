from ibm_watsonx_ai.metanames import GenTextParamsMetaNames as GenParams
from langchain_ibm import WatsonxLLM
import os



def get_llm():
    model_id = "mistralai/mistral-small-3-1-24b-instruct-2503"

    parameters = {
        GenParams.MAX_NEW_TOKENS: 256,
        GenParams.TEMPERATURE: 0.5,
    }

    llm = WatsonxLLM(
        model_id=model_id,
        url=os.environ.get("https://eu-de.ml.cloud.ibm.com"),
        project_id=os.environ.get("39858c2f-7bcb-40fc-944e-25269e6bcfc4"),
        apikey=os.environ.get("CcIhRT-I9xoCL1M-iQssLr3FgILtFuD227S2W263YFEC"),
        params=parameters,
    )

    return llm