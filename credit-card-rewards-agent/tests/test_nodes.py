from pprint import pprint

from agents.nodes import (
    parse_query_node,
    retrieve_rules_node,
    validate_rules_node,
    calculate_rewards_node
)

state = {

    "query": "I am spending ₹50000 on Amazon",

    "parsed_query": {},

    "reward_rules": [],

    "validated_rules": [],

    "comparisons": [],

    "transfer_options": [],

    "clarification_questions": [],

    "recommendation": {}
}

state = parse_query_node(state)

pprint(state)

state = retrieve_rules_node(state)

pprint(state)

state = validate_rules_node(state)

pprint(state)

state = calculate_rewards_node(state)

pprint(state)