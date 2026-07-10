from langgraph.graph import StateGraph, START, END

from agents.state import AgentState

from agents.nodes import (
    parse_query_node,
    retrieve_rules_node,
    validate_rules_node,
    calculate_rewards_node,
    recommendation_node
)

builder = StateGraph(AgentState)

builder.add_node(
    "parse_query",
    parse_query_node
)

builder.add_node(
    "retrieve_rules",
    retrieve_rules_node
)

builder.add_node(
    "validate_rules",
    validate_rules_node
)

builder.add_node(
    "calculate_rewards",
    calculate_rewards_node
)

builder.add_node(
    "recommendation",
    recommendation_node
)

builder.add_edge(
    START,
    "parse_query"
)

builder.add_edge(
    "parse_query",
    "retrieve_rules"
)

builder.add_edge(
    "retrieve_rules",
    "validate_rules"
)

builder.add_edge(
    "validate_rules",
    "calculate_rewards"
)

builder.add_edge(
    "calculate_rewards",
    "recommendation"
)

builder.add_edge(
    "recommendation",
    END
)

graph = builder.compile()