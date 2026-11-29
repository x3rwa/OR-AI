from pathlib import Path
from api_client import get_users, get_posts
from storage import save_json, load_json, save_csv
from report import generate_report


BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"


def main() -> None:

    print("===== OR-AI Data Storage =====")

    users = get_users()
    posts = get_posts()

    save_json(DATA_DIR / "users.json", users)
    save_json(DATA_DIR / "posts.json", posts)

    print("JSON files saved successfully!")

    saved_users = load_json(DATA_DIR / "users.json")
    saved_posts = load_json(DATA_DIR / "posts.json")

    report = generate_report(
        saved_users,
        saved_posts
    )

    save_csv(
        DATA_DIR / "report.csv",
        report,
        fieldnames=[
            "user_id",
            "name",
            "email",
            "total_posts"
        ]
    )

    print(f"Total Users: {len(saved_users)}")
    print(f"Total Posts: {len(saved_posts)}")

    print("CSV report generated successfully!")


if __name__ == "__main__":
    main()