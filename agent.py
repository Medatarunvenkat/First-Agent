import requests
import json
from tool_schema import tools
from tool_executor import execute_tool_call
from config import GROQ_API_KEY,model,BASE_URL



class Agent:
    def __init__(self, conversation):
        self.conversation=conversation

        self.headers={
            "Authorization": "Bearer " + GROQ_API_KEY,
            "Content-Type": "application/json"
        }
    
    def send_req(self,use_tools=False):
        payload={
            "model":model,
            "messages":self.conversation.get_history(),
        }
        if use_tools:
            payload["tools"]=tools
            payload["tool_choice"]="auto"
        resp=requests.post(url=BASE_URL,headers=self.headers,json=payload)
        return resp
    
    def get_resp(self):
        resp=self.send_req(True)
        #print("Status Code:", resp.status_code)
        data=resp.json()
        print("Entire resp :")
        print(json.dumps(data,indent=4))
        msg = data["choices"][0]["message"]

        if "tool_calls" in msg:
            tool_call=msg["tool_calls"][0]
            self.conversation.add_assistant_msg(msg)
            result=execute_tool_call(tool_call)
            function_name=tool_call["function"]["name"]

            self.conversation.add_tool_msg(
            tool_call["id"],
            function_name,
            result
        )
            resp=self.send_req()
            data=resp.json()
            final_answer=data["choices"][0]["message"]["content"]
            self.conversation.add_ai_msg(final_answer)
            return final_answer
        ans = msg["content"]
        self.conversation.add_ai_msg(ans)
        return ans
    
    def chat(self,user_input):
        self.conversation.add_msg(user_input)
        return self.get_resp()