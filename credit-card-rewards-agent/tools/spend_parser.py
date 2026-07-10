import re


class SpendParser:

    CATEGORY_KEYWORDS = {

        "amazon": [
            "amazon",
            "amazon pay",
            "amazon.in"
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
            "fuel",
            "petrol",
            "diesel"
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
            "general spends"
        ]
    }

    PREFERENCE_KEYWORDS = {
        "cashback": ["cashback"],
        "airline_miles": ["miles", "airline miles"],
        "hotel_points": ["marriott", "hilton", "hotel points"]
    }

    @classmethod
    def parse(cls, query: str):

        query_lower = query.lower()

        amount_match = re.search(

            r"₹?\s*([\d,]+)",

            query
        )

        amount = None

        if amount_match:

            amount = int(

                amount_match.group(1)

                .replace(",", "")
            )

        category = None

        for key, keywords in cls.CATEGORY_KEYWORDS.items():

            if any(

                keyword in query_lower

                for keyword in keywords
            ):

                category = key

                break

        return {

            "amount": amount,

            "category": category,

            "reward_preference": None
        }

    @staticmethod
    def extract_amount(query: str):

        match = re.search(r"₹\s?([\d,]+)", query)

        if match:
            return int(match.group(1).replace(",", ""))

        lakh_match = re.search(r"([\d.]+)\s*lakh", query)

        if lakh_match:
            return int(float(lakh_match.group(1)) * 100000)

        return None

    @classmethod
    def extract_category(cls, query: str):

        for category, keywords in cls.CATEGORY_KEYWORDS.items():

            if any(word in query for word in keywords):
                return category

        return None

    @classmethod
    def extract_preference(cls, query: str):

        for preference, keywords in cls.PREFERENCE_KEYWORDS.items():

            if any(word in query for word in keywords):
                return preference

        return None