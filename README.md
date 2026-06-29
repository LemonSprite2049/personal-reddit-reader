# Personal Reddit Reader

Personal Reddit Reader is a small, private, non-commercial, read-only automation script for organizing Reddit content that I already browse manually.

The purpose of this project is to help me efficiently review recent public posts from a limited set of subreddits and public user profiles that I personally configure. The script runs locally and creates a simple personal reading queue or digest for my own use only.

## Intended Use

This project is intended for:

- Personal, non-commercial Reddit browsing
- Read-only access to recent public Reddit content
- A small manually configured allowlist of subreddits and public profiles
- Local organization of posts into a personal reading queue
- Low-volume API usage within Reddit's default free access limits

## Non-Goals

This project is not intended for:

- Commercial use
- Public distribution as a hosted product or service
- Posting, commenting, voting, messaging, or moderation
- Scraping Reddit outside the official OAuth Data API
- Large-scale crawling or archival of Reddit content
- Selling, licensing, or redistributing Reddit data
- Advertising, lead generation, surveillance, or user profiling
- Inferring sensitive attributes about Redditors
- Training, fine-tuning, or evaluating AI, ML, NLP, or LLM models

## How It Works

The script reads a local configuration file, authenticates through Reddit OAuth, and fetches recent public posts from a small list of configured subreddits. It stores minimal local metadata for deduplication and personal reading status.

Example stored metadata may include:

- Post ID
- Title
- Permalink
- Subreddit
- Author username
- Created timestamp
- URL
- Reading status

No content is shared with third parties.

## API Usage Principles

This project follows these principles:

- Use OAuth authentication
- Use a clear and descriptive User-Agent
- Request only the minimum scopes needed
- Prefer read-only scopes such as `read`, `identity`, and optionally `mysubreddits`
- Respect Reddit API rate limits
- Monitor rate-limit response headers where available
- Use caching and backoff to avoid unnecessary requests
- Avoid duplicate or excessive requests
- Keep the configured subreddit/profile list small and intentional

Expected usage is approximately 1-5 queries per minute, depending on configuration, which is intended to remain well below Reddit's default free access limits.

## Devvit Note

Devvit is not suitable for this project because this is not a Reddit-hosted app, moderation tool, or community-facing integration. This is a private local script for my own Reddit reading workflow.

## Local Setup

1. Create a Reddit OAuth application.
2. Copy `.env.example` to `.env`.
3. Fill in your Reddit OAuth credentials.
4. Copy `config.example.json` to `config.json`.
5. Add the subreddits and public usernames you personally want to follow.
6. Install dependencies.
7. Run the script locally.

```bash
pip install -r requirements.txt
python main.py
```

## Configuration

See `config.example.json` for an example configuration.

## Privacy

See `PRIVACY.md` for the privacy and data handling policy.
