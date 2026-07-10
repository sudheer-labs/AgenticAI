from tools.spend_parser import SpendParser
from tools.retriever import Retriever
from tools.rule_validator import RuleValidator
from tools.calculator import RewardCalculator

retriever = Retriever()
# validator = RuleValidator()
# calculator = RewardCalculator()

def parse_query_node(state):

    parsed = SpendParser.parse(

        state["query"]
    )

    state["parsed_query"] = parsed
    print("\n=== Parse Node ===")
    print(state)

    return state


def retrieve_rules_node(state):

    

    parsed = state["parsed_query"]

    rules = retriever.get_reward_rules(

        spend_category=parsed["category"]
    )

    state["reward_rules"] = rules
    print("\n=== Retrieve Node ===")
    print(rules)

    return state

from tools.rule_validator import RuleValidator


def validate_rules_node(state):

    rules = state[
        "reward_rules"
    ]

    validated_rules = RuleValidator.validate_rules(
        rules
    )

    clarifications = RuleValidator.requires_clarification(

        state[
            "parsed_query"
        ]
    )

    state[
        "validated_rules"
    ] = validated_rules

    state[
        "clarification_questions"
    ] = clarifications

    print(

        "\n=== Validate Node ==="

    )

    print(

        validated_rules
    )

    return state

def recommendation_node(state):

    comparisons = state[
        "comparisons"
    ]

    if not comparisons:

        state[
            "recommendation"
        ] = {

            "message":

            "No recommendation available."
        }

        return state

    best_card = comparisons[0]

    alternatives = comparisons[1:3]

    message = (

        f"Based on your spend, "

        f"{best_card['card_name']} "

        f"gives the highest reward "

        f"of ₹{best_card['reward_value']} "

        f"with an effective return "

        f"of {best_card['effective_return']}%."
    )

    state[
        "recommendation"
    ] = {

        "message": message,

        "best_card": best_card,

        "alternatives": alternatives
    }

    return state


def calculate_rewards_node(state):

    parsed_query = state["parsed_query"]

    amount = parsed_query.get("amount")

    rules = state["validated_rules"]

    if not amount:

        state["comparisons"] = []

        return state

    comparisons = RewardCalculator.compare_cards(

        amount=amount,

        rules=rules
    )

    state["comparisons"] = comparisons

    print("\n=== Calculate Rewards Node ===")

    print(comparisons)

    return state