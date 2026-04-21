from agents.graph_agent import build_graph_agent

agent = build_graph_agent()

response = agent.invoke({
    "messages": [
        {"role": "user", "content": "What is PE ratio of Reliance?"}
    ]
})

print(response["messages"][-1].content)