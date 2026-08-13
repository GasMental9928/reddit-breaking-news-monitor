# Reddit Breaking News Monitor

A small non-commercial, read-only monitoring application for detecting emerging news stories from selected public Reddit communities.

## Purpose

The application uses the Reddit Data API to monitor public posts from a small predefined set of news and politics-related subreddits.

The initial use case is detecting emerging U.S. political news, including time-sensitive stories related to Donald Trump and U.S. government activity.

## Planned subreddits

- r/politics
- r/news
- r/worldnews
- r/Conservative

## Data used

The application only processes public post-level information required for news detection, including:

- post ID
- title
- subreddit
- creation timestamp
- score
- number of comments
- linked URL

## How it works

The monitor periodically checks Reddit's public `/new` and `/rising` listings.

It will use:

1. Topic and keyword matching
2. Post freshness
3. Score growth
4. Comment growth
5. Cross-subreddit story detection

to identify rapidly developing news stories.

## Privacy and API usage

This application is read-only.

It does not:

- create posts
- comment
- vote
- send private messages
- perform moderation actions
- profile Reddit users
- infer political affiliation or other sensitive characteristics
- associate Reddit users with off-platform identities

The application is intended for private, non-commercial news monitoring.

## Status

Early prototype. Reddit Data API access is pending approval.
