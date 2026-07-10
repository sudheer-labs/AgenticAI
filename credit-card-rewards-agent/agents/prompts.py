REWARD_RULE_EXTRACTION_PROMPT = """
You are an expert credit-card reward extraction engine.

Extract ONLY explicitly mentioned reward rules.

Return JSON in the following format:

{
    "reward_rules": [
        {
            "spend_category": "",
            "reward_type": "",
            "reward_rate": 0,
            "reward_unit": "",
            "monthly_cap": null,
            "annual_cap": null,
            "exclusion_flag": false,
            "milestone_condition": null,
            "confidence_score": 1.0
        }
    ],

    "transfer_partners": [
        {
            "partner_name": "",
            "partner_type": "",
            "transfer_ratio": "",
            "minimum_points": null,
            "maximum_points": null,
            "effective_date": null
        }
    ]
}

Rules:

1. Extract only explicit reward rules.
2. Ignore marketing language.
3. Ignore examples.
4. Ignore customer-care information.
5. Ignore generic terms and conditions.
6. Extract reward caps whenever present.
7. Extract exclusions whenever present.
8. Extract transfer partners whenever present.
9. Set confidence_score between 0 and 1.
10. Return valid JSON only.

IMPORTANT RULES:

1. Ignore marketing text.

2. Ignore informational sentences.

3. Ignore dates.

4. Ignore terms such as:
   - "from 20th April 2024 onwards"
   - "terms and conditions apply"
   - "contact customer care"

5. Ignore rewards where reward_rate = 0.

6. Extract only actual earning rules.

7. Discounts and reward points are different reward types.

8. Do not create duplicate rules.

Card name:

{card_name}

Chunk:

{chunk_text}

"""