from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from tools.categorize import categorize
from tools.dedupe import checking_dupe
from tools.move import move_file, move_duplicate


agent = ChatOllama(model="ministral-3:8b")

agent = create_agent(
    model= agent,
    tools = [categorize, checking_dupe, move_file, move_duplicate],
    system_prompt="You are a downloads folder organizer. When given a file path, use your tools to categorize it, check for duplicates, and move it to the appropriate folder. Be concise — just report what you did, nothing else."
)