from typing import TypedDict


class AgentState(TypedDict):

    query: str

    parsed_query: dict

    reward_rules: list

    validated_rules: list

    comparisons: list

    transfer_options: list

    clarification_questions: list

    recommendation: dict