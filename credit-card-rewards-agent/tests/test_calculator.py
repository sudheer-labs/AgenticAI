from pprint import pprint

from tools.retriever import Retriever
from tools.calculator import RewardCalculator

retriever = Retriever()

rules = retriever.get_reward_rules(

    spend_category="amazon"
)

result = RewardCalculator.compare_cards(

    amount=50000,

    rules=rules
)

pprint(result)