import datetime
import requests
def getTime():
    now = datetime.datetime.now()
    current_time = now.strftime("%H:%M:%S")
    return current_time

def getWeather(city):
    url=f"https://wttr.in/{city}?format=3"
    response = requests.get(url,timeout=10)
    return response.text

def getCurrentCity():
    return "Bengaluru"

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
}
,{
    "type":"function",
    "function":{
        "name": "getWeather",
        "description": "Get the weather for a given city",
        "parameters": {
            "type": "object",
            "properties": {
                "city": {
                    "type": "string",
                    "description": "The city for which to get the weather"
                }
            },
            "required": ["city"]
        }
    }
}
,{
    "type":"function",
    "function":{
        "name": "getCurrentCity",
        "description": "Get the current city",
        "parameters": {
            "type": "object",
            "properties": {}
        }
    }
}
]

m1={"getTime": getTime, "getWeather": getWeather, "getCurrentCity": getCurrentCity}