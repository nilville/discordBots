# Discord Bot Collection

A collection of Discord bots offering various functionalities including AI chat, free game notifications, and movie information.

## Features

### AI Chat Bot
- Command: `$ai <your question>`
- Uses OpenRouter AI API to generate responses
- Personality: 9A7BA, a direct and concise AI assistant
- Handles long responses by splitting them into chunks

### Free Games Bot
- Command: `$new`
- Fetches current free games from Epic Games Store
- Displays game titles and links to claim them
- Uses GamerPower API to get game information

### Movie Information Bot
- Command: `$new`
- Fetches popular movies from TMDB API
- Displays detailed movie information including:
  - Title and overview
  - Release date
  - Rating and vote count
  - Movie poster

## Setup

1. Create a `.env` file with the following keys:
```
DISCORD_BOT_TOKEN1=<AI bot token>
DISCORD_BOT_TOKEN2=<Free games bot token>
DISCORD_BOT_TOKEN3=<Movie bot token>
API_KEY=<TMDB API key>
apiKey=<OpenRouter API key>
```

2. Install required packages:
```bash
pip install discord.py python-dotenv requests openai
```

3. Run any of the bots:
```bash
python ai_demo.py
python freeGames_demo.py
python movie_demo.py
```

## Requirements
- Python 3.8+
- Discord.py
- OpenAI API access
- TMDB API key
- Discord Bot tokens

## Notes
- Each bot runs independently with its own token
- All bots use `$` as the command prefix
- Make sure to enable required intents in Discord Developer Portal