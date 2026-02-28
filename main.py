from agent import create_agent

def main():
    agent = create_agent()

    print("Smart Utility Agent (type 'exit' to quit)")
    
    while True:
        user_input = input("\nYou: ")

        if user_input.lower() == "exit":
            break

        response = agent.invoke({"input": user_input})
        print("\nAgent:", response["output"])

if __name__ == "__main__":
    main()