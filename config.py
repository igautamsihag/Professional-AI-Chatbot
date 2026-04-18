import os 
from openai import OpenAI 
from dotenv import load_dotenv 

load_dotenv(override=True)

openai = OpenAI()
gemini = OpenAI(api_key=os.getenv("GEMINI_API_KEY"), base_url="https://generativelanguage.googleapis.com/v1beta/openai/")

pushover_url="https://api.pushover.net/1/messages.json"
pushover_user=os.getenv("PUSHOVER_USER")
pushover_token=os.getenv("PUSHOVER_TOKEN")