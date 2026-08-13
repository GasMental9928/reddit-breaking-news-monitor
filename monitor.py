"""
Read-only Reddit breaking news monitor.

This prototype is intended to monitor selected public subreddit listings
through the official Reddit Data API after API access has been approved.
"""

SUBREDDITS = [
    "politics",
    "news",
    "worldnews",
    "Conservative",
]

KEYWORDS = [
    "trump",
    "donald trump",
    "trump administration",
]

LISTINGS = [
    "new",
    "rising",
]


def main():
    print("Reddit Breaking News Monitor")
    print("Data API access pending approval.")
    print()
    print("Subreddits:")

    for subreddit in SUBREDDITS:
        print(f"  r/{subreddit}")


if __name__ == "__main__":
    main()
