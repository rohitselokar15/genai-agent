from app.agent.agent import ask_agent


question = "Explain what an AI agent is in 50 words."

answer = ask_agent(question)

print("\nAI Response:")
print(answer)