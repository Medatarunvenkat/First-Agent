import json
from tools import calc

available_functions={
    "calc": calc
}

def execute_tool_call(tool_call):
    function_name=tool_call["function"]["name"]
    function_args=json.loads(
        tool_call["function"]["arguments"]
    )
    function_to_call=available_functions[function_name]
    return function_to_call(**function_args)