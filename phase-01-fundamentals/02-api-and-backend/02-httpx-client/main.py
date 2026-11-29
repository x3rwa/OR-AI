from api_client import get_users, get_posts


def main() -> None:

    users = get_users()

    posts = get_posts()

    print("===== OR-AI API Data Collector =====")

    print(f"\nTotal Users: {len(users)}")
    print(f"Total Posts: {len(posts)}")

    print("\n===== User Report =====")

    for user in users:

        user_posts = [
            post for post in posts
            if post["userId"] == user["id"]
        ]

        count = len(user_posts)

        print(f"{user['name']}: {count} posts")

    print("\n===== Completed =====")


if __name__ == "__main__":
    main()