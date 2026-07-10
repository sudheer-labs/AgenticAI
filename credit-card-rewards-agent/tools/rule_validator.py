class RuleValidator:

    MIN_CONFIDENCE = 0.7

    @classmethod
    def validate_rules(cls, rules):

        validated_rules = []

        seen = set()

        for rule in rules:

            confidence = float(
                rule.get(
                    "confidence_score",
                    1.0
                )
            )

            reward_rate = float(
                rule.get(
                    "reward_rate",
                    0
                )
            )

            milestone = (
                rule.get(
                    "milestone_condition"
                )
                or ""
            ).lower()

            if confidence < cls.MIN_CONFIDENCE:
                continue

            if reward_rate <= 0:
                continue

            if rule.get(
                "exclusion_flag",
                False
            ):
                continue

            invalid_phrases = [

                "from",

                "terms and conditions",

                "customer care"
            ]

            if any(

                phrase in milestone

                for phrase in invalid_phrases
            ):

                continue

            key = (

                rule["card_name"],

                rule["spend_category"],

                reward_rate,

                rule["reward_type"],

                rule.get(
                    "monthly_cap"
                ),

                rule.get(
                    "annual_cap"
                ),

                rule.get(
                    "milestone_condition"
                )
            )

            if key in seen:
                continue

            seen.add(key)

            validated_rules.append(rule)

        return validated_rules

    @staticmethod
    def requires_clarification(parsed_query):

        questions = []

        if not parsed_query.get(
            "category"
        ):

            questions.append(
                "Which category are you spending on?"
            )

        if not parsed_query.get(
            "amount"
        ):

            questions.append(
                "What is the spend amount?"
            )

        return questions