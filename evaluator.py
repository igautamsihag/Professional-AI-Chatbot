from schemas import Evaluation
from config import gemini

class Evaluator:

    def __init__(self, linkedin, name):
        self.linkedin = linkedin
        self.name = name 

    
    def system_prompt(self):
        return f"""
        You are an evaluator. You are given a conversation between the user and the agent. Your task is to evaluate whether the latest reply 
        of the agent is acceptable or not and provide feedback. The agent is representing {self.name} on their website. The agent's responsibilty 
        is to answer questions related to {self.name}'s background, career, skills and experience. The agent has been asked to be professional and. 
        engaging as if talking to potential client or future employer who came across the website. The agent has been provided with a summary of  
        {self.name}'s linkedin profile for reference while answering questions.  \n\n 
        Here is the summary of {self.name}'s linkedin: {self.linkedin} \n\n 
        With this context, evaluate the latest reply of the agent whether it is acceptable or not and provide feedback."""
    
    def user_prompt(self, reply, message, history):
        return f"""
        Here is the conversation between the agent and the user: {history} \n 
        Here is the latest message of the user: {message} \n 
        Here is the latest reply of the agent: {reply} \n 
        With this context, evaluate the latest reply of the agent whether it is acceptable or not and provide feedback."""
    
    
    def evaluate(self, reply, message, history) -> Evaluation:
        messages = [{"role": "system", "content": self.system_prompt()}] + [{"role": "user", "content": self.user_prompt(reply, message, history)}]
        response = gemini.beta.chat.completions.parse(model="gemini-2.5-flash", messages=messages, response_format=Evaluation)
        return response.choices[0].message.parsed 
    

