from collections import Counter


def generate_report(
    users: list[dict],
    posts: list[dict]
) -> list[dict]:

    post_counts = Counter(
        post["userId"] for post in posts
    )

    report = []

    for user in users:

        report.append({
            "user_id": user["id"],
            "name": user["name"],
            "email": user["email"],
            "total_posts": post_counts[user["id"]]
        })

    return report