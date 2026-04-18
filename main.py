from PyPDF2 import PdfReader
from agent import Agent
from config import openai
from tools import tools, handle_tool_calls
from evaluator import Evaluator
import gradio as gr

reader = PdfReader("Profile.pdf")
linkedin=""

for page in reader.pages:
    text = page.extract_text()
    if text:
        linkedin+=text 

name="Gautam Sihag"

agent=Agent(linkedin, name)
evaluator=Evaluator(linkedin, name)

def chat(message, history):
    messages = [{"role": "system", "content": agent.system_prompt()}] + history + [{"role": "user", "content": message}]

    max_loop = 10
    qa_try = 3
    
    for _ in range(max_loop):

        response = openai.chat.completions.create(model="gpt-5-nano", messages=messages, tools=tools)
        if response.choices[0].finish_reason == "tool_calls":
            assistant_message = response.choices[0].message
            tool_calls = assistant_message.tool_calls
            result = handle_tool_calls(tool_calls)
            messages.append(assistant_message)
            messages.extend(result)
            continue

        reply = response.choices[0].message.content
        
        for _ in range(qa_try):
            quality = evaluator.evaluate(reply, message, history)
            if quality.is_acceptable:
                return reply
            reply = agent.rerun(reply, message, history, quality.feedback)

        return reply



if __name__ == "__main__":
    print("launching...")
    gr.ChatInterface(chat).launch()