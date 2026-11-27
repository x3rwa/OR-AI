tickets = [
    {"id": 1, "message": "I forgot my password"},
    {"id": 2, "message": "I want a refund"},
    {"id": 3, "message": "The application keeps crashing"},
    {"id": 4, "message": "How can I contact support?"},
    {"id": 5, "message": "My payment failed"},
    {"id": 6, "message": "I cannot login"}
]


def classify_ticket(message: str) -> str:

    message = message.lower()

    if "password" in message or "login" in message:
        return "Account"

    elif "refund" in message or "payment" in message:
        return "Financial"

    elif "crashing" in message or "error" in message:
        return "Technical"

    else:
        return "General"


def process_tickets(tickets: list[dict]) -> list[dict]:

    for ticket in tickets:
        category = classify_ticket(ticket["message"])
        ticket["category"] = category

    return tickets


def get_summary(tickets: list[dict]) -> dict[str, int]:

    counts = {
        "Account": 0,
        "Financial": 0,
        "Technical": 0,
        "General": 0
    }

    for ticket in tickets:
        category = ticket["category"]
        counts[category] += 1

    return counts


def display_report(
    tickets: list[dict],
    summary: dict[str, int]
) -> None:

    print("===== OR-AI Ticket Classifier =====")

    for ticket in tickets:
        print(f"Ticket {ticket['id']}: {ticket['category']}")

    print("\n===== Summary =====")
    print("Total Tickets:", len(tickets))

    for category, count in summary.items():
        print(f"{category}: {count}")


processed_tickets = process_tickets(tickets)

summary = get_summary(processed_tickets)

display_report(processed_tickets, summary)