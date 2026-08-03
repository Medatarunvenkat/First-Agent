class Conversation:
    def __init__(self,sys_prom):
        self.sys_prom=sys_prom
        self.msgs=[{
            "role":"system",
            "content":sys_prom
        }]
    def add_msg(self,msg):
        self.msgs.append({
            "role":"user",
            "content":msg
        })
    def add_ai_msg(self,msg):
        self.msgs.append({
            "role":"assistant",
            "content":msg
        })
    def add_tool_msg(self, tool_call_id, function_name, result):
        self.msgs.append({
            "role": "tool",
            "tool_call_id": tool_call_id,
            "name": function_name,
            "content": str(result)
        })
    def add_assistant_msg(self, msg):
        self.msgs.append(msg)
    def get_history(self):
        return self.msgs
    def new_chat(self):
        self.msgs=[{
            "role":"system",
            "content":self.sys_prom
        }]