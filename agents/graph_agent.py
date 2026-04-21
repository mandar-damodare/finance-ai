from langchain.agents import create_agent
from llm_router import smart_route
from langchain_core.tools import tool


@tool
def get_pe_ratio(company: str):
    """Get PE ratio"""
    return f"{company} PE Ratio = 24.5"


@tool
def get_market_cap(company: str):
    """Get market cap"""
    return f"{company} Market Cap = ₹8.4 lakh crore"


def build_graph_agent():
    llm = smart_route("quick_chat")

    tools = [
        get_pe_ratio,
        get_market_cap
    ]

    agent = create_agent(
        model=llm,
        tools=tools
    )

    return agent