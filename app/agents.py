from autogen_agentchat.agents import AssistantAgent
from autogen_ext.models.ollama import OllamaChatCompletionClient

model_client = OllamaChatCompletionClient(
    model="qwen2.5-coder:3b"
)

coder = AssistantAgent(
    "coder",
    model_client=model_client,
    system_message="""
You are an expert software engineer.

Generate clean and correct code.

Return only code.
"""
)

reviewer = AssistantAgent(
    "reviewer",
    model_client=model_client,
    system_message="""
You are a strict code reviewer.

Review the code.

Reply APPROVED if correct.
Otherwise provide corrections.
"""
)