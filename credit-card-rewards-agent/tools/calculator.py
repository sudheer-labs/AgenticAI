class RewardCalculator:

    @staticmethod
    def calculate(

        card_name: str,

        reward_rate,

        amount: float,

        reward_type: str,

        reward_unit: str,

        monthly_cap=None,

        annual_cap=None
    ):

        amount = float(
            amount
        )

        reward_rate = float(
            reward_rate
        )

        reward_type = reward_type.lower()

        reward_unit = reward_unit.lower()

        reward_value = 0

        effective_return = 0

        # Cashback / discount

        if reward_unit == "%":

            reward_value = (

                amount

                * reward_rate

                / 100
            )

            effective_return = reward_rate

        # Miles

        MILE_VALUE = 1.8

        if "mile" in reward_unit:

            reward_value = (

                amount / 100

            ) * reward_rate

            reward_value = (

                reward_value

                * MILE_VALUE
            )

            effective_return = (

                reward_value

                / amount

            ) * 100

        # Points

        elif "point" in reward_type:

            reward_value = (

                amount

                / 100

            ) * reward_rate

            effective_return = (

                reward_value

                / amount

            ) * 100

        else:

            reward_value = (

                amount

                / 100

            ) * reward_rate

            effective_return = (

                reward_value

                / amount

            ) * 100

        if monthly_cap:

            reward_value = min(

                reward_value,

                float(
                    monthly_cap
                )
            )

        if annual_cap:

            reward_value = min(

                reward_value,

                float(
                    annual_cap
                )
            )

        return {

            "card_name": card_name,

            "reward_type": reward_type,

            "reward_rate": reward_rate,

            "reward_unit": reward_unit,

            "reward_value": round(

                reward_value,

                2
            ),

            "effective_return": round(

                effective_return,

                2
            )
        }

    @classmethod
    def compare_cards(
        cls,
        amount: float,
        rules: list
    ):

        best_per_card = {}

        for rule in rules:

            result = cls.calculate(

                card_name=rule["card_name"],

                reward_rate=rule["reward_rate"],

                reward_type=rule["reward_type"],

                reward_unit=rule["reward_unit"],

                amount=amount,

                monthly_cap=rule.get(
                    "monthly_cap"
                ),

                annual_cap=rule.get(
                    "annual_cap"
                )
            )

            card_name = result[
                "card_name"
            ]

            if (

                card_name not in best_per_card

                or

                result["reward_value"]

                >

                best_per_card[
                    card_name
                ]["reward_value"]

            ):

                best_per_card[
                    card_name
                ] = result

        comparisons = list(

            best_per_card.values()

        )

        comparisons.sort(

            key=lambda x:

            x["reward_value"],

            reverse=True
        )

        return comparisons