import os 
import json 
import requests 
import config


def push(message):
    requests.post(config.pushover_url, data={"user": config.pushover_user, "token": config.pushover_token, "message": message})


def record_user_details(email, name="Name not provided", notes="Note not provided"):
    push(f"Recording user with name: {name}, email: {email} and notes: {notes}")
    return {"success": "ok"}

def record_unknown_question(question):
    push(f"Recording unknown question: {question} that couldn't be answered")
    return {"success": "ok"}

record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this tool to record the details of the user who is interested in getting in touch",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "Email address of the user"
            },
            "name": {
                "type": "string",
                "description": "Name of the user"
            },
            "notes": {
                "type": "string",
                "description": "Any additional information about the conversation that maybe worth recording to give context"
            }
        },
        "required": ["email"],
        "additionalProperties": False
    }
}

record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Use this tool to record the unknown question that couldn't be answered as you dont't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question that couldn't be answered"
            }
        },
        "required": ["question"],
        "additionalProperties": False
    }
}

tools=[{"type": "function", "function": record_user_details_json}, {"type": "function", "function": record_unknown_question_json}]

def handle_tool_calls(tool_calls):
    results=[]
    for tool_call in tool_calls:
        tool_name = tool_call.function.name
        arguments = json.loads(tool_call.function.arguments)

        if tool_name == "record_user_details":
            result = record_user_details(**arguments)
        elif tool_name == "record_unknown_question":
            result = record_unknown_question(**arguments)

        results.append({"role": "tool", "content": json.dumps(result), "tool_call_id": tool_call.id})

    return results




