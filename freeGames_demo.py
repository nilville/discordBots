import requests
import discord
from discord.ext import commands
from dotenv import load_dotenv
import os
import json

load_dotenv()

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

def pp():
    url = 'https://www.gamerpower.com/api/filter?platform=epic-games-store'
    response = requests.get(url)
    games = response.json()
    result = []
    for game in games[:2]:
        game_title = game['title']
        game_url = game['open_giveaway_url']
        result.append(f'{game_title}\n{game_url}')
    return '\n\n'.join(result)

@bot.command()
async def new(ctx):
    free_games = pp()
    await ctx.send(free_games)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected')

bot.run(os.getenv('DISCORD_BOT_TOKEN2'))