from pprint import pprint

from agents.graph import graph


response = graph.invoke(

    {
        "query": "I am spending ₹50000 on flights"
    }

)

print("\n========== FINAL ==========\n")

pprint(response)