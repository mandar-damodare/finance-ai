from config import CONFIG

# OpenAI
from langchain_openai import ChatOpenAI

# Groq
from langchain_groq import ChatGroq

# Ollama
from langchain_ollama import ChatOllama


def load_llm(provider=None):
    provider = provider or CONFIG["provider"]

    provider = provider.lower()

    if provider == "openai":
        return ChatOpenAI(
            api_key=CONFIG["openai_key"],
            model="gpt-4o-mini",
            temperature=0.2
        )

    elif provider == "groq":
        return ChatOllama(
            #api_key=CONFIG["groq_key"],
            model="llama3.2",
            temperature=0.2
        )

    elif provider == "ollama":
        return ChatOllama(
            model="llama3",
            temperature=0.2
        )

    else:
        # fallback
        return ChatOpenAI(
            api_key=CONFIG["openai_key"],
            model="gpt-4o-mini",
            temperature=0.2
        )


def smart_route(task_type: str):
    """
    Route task intelligently
    """

    task_type = task_type.lower()

    if task_type in ["deep_analysis", "valuation", "complex_reasoning"]:
        return load_llm("openai")

    elif task_type in ["quick_chat", "summary", "fast_answer"]:
        return load_llm("groq") # groq is faster and cheaper for quick tasks

    elif task_type in ["offline", "private"]:
        return load_llm("ollama")

    else:
        return load_llm(CONFIG["provider"])