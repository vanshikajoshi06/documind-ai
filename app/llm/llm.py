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
        url=os.getenv("https://eu-de.ml.cloud.ibm.com"),
        project_id=os.getenv("39858c2f-7bcb-40fc-944e-25269e6bcfc4"),
        apikey=os.getenv("CcIhRT-I9xoCL1M-iQssLr3FgILtFuD227S2W263YFEC"),
        params=parameters,
    )

    return llm