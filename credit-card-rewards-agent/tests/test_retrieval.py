# from tools.retriever import Retriever

# retriever = Retriever()

# rules = retriever.get_reward_rules(
#     spend_category="amazon"
# )

# print("\nReward Rules:\n")

# for rule in rules:
#     print(f"Rule: {rule}")


from tools.spend_parser import SpendParser

print(
    SpendParser.parse(
        "I am paying ₹25,000 insurance premium. Which card should I use?"
    )
)