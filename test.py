from llm_router import smart_route

llm = smart_route("deep_analysis")

response = llm.invoke("What is Reliance Industries? Explain in 40 words.")

print(response.content)