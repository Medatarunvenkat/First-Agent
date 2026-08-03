tools=[
    {
        "type":"function",
        "function":{
            "name":"calc",
            "description":"Evaluate an expression",
            "parameters":{
                "type":"object",
                "properties":{
                    "expr":{
                        "type":"string",
                        "description":"Math expression"
                    }
                },
                "required":["expr"]
            }
        }
    }
]