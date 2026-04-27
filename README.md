## Professional AI Chatbot 

With the advancement of AI in our lives especially tech, it has provided us numerous opportunities to automate repetitive tasks. 
People often struggle to present information clearly in resumes. Also, recruiters spend a lot of time digging through LinkedIn profiles
to find relevant information. Therefore, I created an AI chatbot that allows the recruiter to talk with lLM model about my 
professional background, skills and experience. 

## Usage 

Users can access this chatbot by visiting contact page on my Portfolio website. 
Here is the link: https://gautamsihag.vercel.app

## Architecture 

<img width="940" height="407" alt="Untitled" src="https://github.com/user-attachments/assets/de745be3-7e54-4e6c-80f7-c900807a7bb2" />

## Flow of the AI system

1. Recruiter sends the message
2. Agent receives it and builds a prompt, providing context from the RAG System
3. LLM model generates a response.
4. Evaluator checks if the response is good enough
5. Response Accepted? — if Yes, it goes to Chat and the user sees the reply. If No, it loops back to LLM model to try again

## Supporting System 

1. RAG System — stores LinkedIn Profile PDF, feeds context to the Agent for accurate responses
2. Notification System — when OpenAI makes a tool call it triggers a Pushover to notify

## Example 

<img width="1229" height="642" alt="Screenshot 2026-04-27 at 3 10 42 pm" src="https://github.com/user-attachments/assets/8fa166fc-fa4c-4fa0-8ccb-03a584f43792" />

