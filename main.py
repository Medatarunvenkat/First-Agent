from conversation import Conversation
from agent import Agent

def main():
    sys_prom="You are an AI assistant"
    conversation=Conversation(sys_prom)
    agent=Agent(conversation)

    print("AI Agent started...")
    print("Type quit to close")

    while True:
        user_input=input("Enter a msg --> ")
        if user_input.lower()=="quit":
            print("Thank you !")
            break
        resp=agent.chat(user_input)
        print("AI Resp : ",resp)
        print()

if __name__=="__main__":
    main()