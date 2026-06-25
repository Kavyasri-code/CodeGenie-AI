from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import (
    TextMentionTermination,
    MaxMessageTermination,
)

from .agents import coder, reviewer

termination = (
    TextMentionTermination("APPROVED")
    | MaxMessageTermination(10)
)

team = RoundRobinGroupChat(
    [coder, reviewer],
    termination_condition=termination
)