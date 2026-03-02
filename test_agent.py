from app.llm.agent import ask_agent

while True:
    q = input("You: ")
    print("Agent:", ask_agent(q))




