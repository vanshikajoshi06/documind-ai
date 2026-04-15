from langchain.agents import initialize_agent
from langchain.agents import AgentType

from app.agents.tools import tools
from app.llm.llm import get_llm   


def get_agent():
    llm = get_llm()

    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

    return agent