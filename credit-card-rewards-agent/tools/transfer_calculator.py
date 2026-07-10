class TransferCalculator:

    PARTNER_VALUES = {

        "Marriott": 0.8,

        "Accor": 1.2,

        "Air India": 1.0
    }

    @classmethod
    def calculate_transfer_value(

        cls,

        partner_name: str,

        points: int
    ):

        value_per_point = cls.PARTNER_VALUES.get(

            partner_name,

            1.0
        )

        estimated_value = (

            points * value_per_point
        )

        return {

            "partner_name": partner_name,

            "points": points,

            "estimated_value": round(

                estimated_value,

                2
            )
        }