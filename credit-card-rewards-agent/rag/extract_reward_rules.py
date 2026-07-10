import json
from openai import OpenAI

from agents.prompts import REWARD_RULE_EXTRACTION_PROMPT
from rag.models import RewardRule, TransferPartner


class RewardRuleExtractor:

    CATEGORY_MAPPING = {

        "amazon": [
            "amazon",
            "www.amazon.in",
            "amazon pay"
        ],

        "travel": [
            "travel",
            "flight",
            "flights",
            "hotel",
            "hotels",
            "airline",
            "airlines"
        ],

        "fuel": [
            "fuel"
        ],

        "dining": [
            "restaurant",
            "restaurants",
            "dining",
            "food"
        ],

        "shopping": [
            "shopping",
            "retail"
        ],

        "utilities": [
            "utility",
            "utilities",
            "electricity",
            "water bill",
            "gas bill",
            "telecom"
        ],

        "insurance": [
            "insurance"
        ],

        "general": [
            "all purchases",
            "other purchases",
            "general spends",
            "all transactions"
        ]
    }

    def __init__(self):

        self.client = OpenAI()

    @classmethod
    def normalize_category(
        cls,
        category_text: str
    ) -> str:

        if not category_text:

            return "other"

        category_text = category_text.lower()

        for normalized_category, keywords in cls.CATEGORY_MAPPING.items():

            if any(
                keyword in category_text
                for keyword in keywords
            ):

                return normalized_category

        return "other"

    def extract(
        self,
        chunk_text: str,
        card_name: str
    ):

        response = self.client.chat.completions.create(

            model="gpt-4o-mini",

            temperature=0,

            response_format={"type": "json_object"},

            messages=[

                {
                    "role": "system",
                    "content": REWARD_RULE_EXTRACTION_PROMPT
                },

                {
                    "role": "user",
                    "content": chunk_text
                }
            ]
        )

        data = json.loads(

            response.choices[0].message.content
        )

        rules = []

        for item in data.get(
            "reward_rules",
            []
        ):

            normalized_category = self.normalize_category(

                item.get(
                    "spend_category",
                    ""
                )
            )

            rules.append(

                RewardRule(

                    card_name=card_name,

                    spend_category=normalized_category,

                    reward_type=item.get(
                        "reward_type",
                        "reward_points"
                    ),

                    reward_rate=item.get(
                        "reward_rate",
                        0
                    ),

                    reward_unit=item.get(
                        "reward_unit",
                        "%"
                    ),

                    monthly_cap=item.get(
                        "monthly_cap"
                    ),

                    annual_cap=item.get(
                        "annual_cap"
                    ),

                    exclusion_flag=item.get(
                        "exclusion_flag",
                        False
                    ),

                    milestone_condition=item.get(
                        "milestone_condition"
                    ),

                    confidence_score=item.get(
                        "confidence_score",
                        1.0
                    )
                )
            )

        partners = []

        for item in data.get(
            "transfer_partners",
            []
        ):

            partners.append(

                TransferPartner(

                    card_name=card_name,

                    partner_name=item.get(
                        "partner_name"
                    ),

                    partner_type=item.get(
                        "partner_type"
                    ),

                    transfer_ratio=item.get(
                        "transfer_ratio"
                    ),

                    minimum_points=item.get(
                        "minimum_points"
                    ),

                    maximum_points=item.get(
                        "maximum_points"
                    ),

                    effective_date=item.get(
                        "effective_date"
                    )
                )
            )

        return rules, partners