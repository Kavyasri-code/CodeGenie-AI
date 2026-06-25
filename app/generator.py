from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import (
    TextMentionTermination,
    MaxMessageTermination,
)

from .agents import coder, reviewer


async def generate_code(prompt):

    termination = (
        TextMentionTermination("APPROVED")
        | MaxMessageTermination(6)
    )

    team = RoundRobinGroupChat(
        [coder, reviewer],
        termination_condition=termination,
    )

    final_output = ""

    async for msg in team.run_stream(task=prompt):

        if hasattr(msg, "source") and msg.source == "coder":
            final_output = msg.content

    return final_output