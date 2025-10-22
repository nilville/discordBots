import requests
from dotenv import load_dotenv
import os
import discord
from discord.ext import commands
import random

load_dotenv()

API_KEY = os.getenv("API_KEY")

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command(name='new')
async def get_movie(ctx):
    url = f'https://api.themoviedb.org/3/movie/popular?api_key={API_KEY}'
    response = requests.get(url)
    movies = response.json()
    
    # Loop through all movies in the results
    for movie in movies['results']:
        # Create full image URL
        poster_url = f"https://image.tmdb.org/t/p/original{movie['poster_path']}"
        
        # Create an embedded message
        embed = discord.Embed(
            title=movie['title'],
            description=movie['overview'],
            color=discord.Color.blue()
        )
        
        embed.add_field(name="Release Date", value=movie['release_date'], inline=True)
        embed.add_field(name="Rating", value=f"{movie['vote_average']}/10", inline=True)
        embed.add_field(name="Number of Ratings", value=movie['vote_count'], inline=True)
        embed.set_image(url=poster_url)
        
        await ctx.send(embed=embed)

@bot.event
async def on_ready():
    print(f'{bot.user} connected')

bot.run(os.getenv('DISCORD_BOT_TOKEN3'))