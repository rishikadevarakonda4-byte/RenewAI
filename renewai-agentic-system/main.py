from workflows.renewal_graph import graph

state = {
    "customer":{
        "name":"Rajesh",
        "preferred_channel":"whatsapp",
        "language":"Hindi"
    },
    "policy":{
        "premium_amount":24000
    }
}

result = graph.invoke(state)

print(result)
"""Entrypoint for the RenewAI Agentic System (starter)."""

from api.server import app


def main():
    print("RenewAI Agentic System - placeholder main")


if __name__ == "__main__":
    main()
