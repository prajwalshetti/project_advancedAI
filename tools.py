import datetime
def getTime():
    now = datetime.datetime.now()
    current_time = now.strftime("%H:%M:%S")
    return current_time



TOOLS=[{
    "type":"function",
    "function":{
        "name": "getTime",
        "description": "Get the current time",
        "parameters": {
            "type": "object",
            "properties": {}
        }
    }
}]









m1={"getTime": getTime}