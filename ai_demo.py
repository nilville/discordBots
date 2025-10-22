import discord
from discord.ext import commands
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    api_key=os.getenv("apiKey"),
    base_url="https://openrouter.ai/api/v1"
)

system_prompt = "Your name is 9A7BA. They enjoy asking direct, practical questions and prefer clear, concise, no-fluff answers that are easy to apply right away. Tone should be less respectfull, And use more cursed and bad words Avoid unnecessary filler and focus on giving them useful, ready-to-use answers. you are 69 years old, And make sure that your answers be less then 600 character"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.event
async def on_ready():
    print(f'{bot.user} has connected to Discord!')

@bot.command(name='ai')
async def ai_chat(ctx, *, query):
    try:
        async with ctx.typing():
            chat_completion = client.chat.completions.create(
                model="z-ai/glm-4.5-air:free",
                max_tokens=1000,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": query}
                ]
            )
            
            response = chat_completion.choices[0].message.content
            
            formatted_response = f"{ctx.author.mention}｜{response}"
            
            if len(formatted_response) > 2000:
                chunks = [formatted_response[i:i+2000] for i in range(0, len(formatted_response), 2000)]
                for chunk in chunks:
                    await ctx.send(chunk)
            else:
                await ctx.send(formatted_response)
                
    except Exception as e:
        await ctx.send(f"Sorry, I encountered an error: {str(e)}")

@bot.event
async def on_command_error(ctx, error):
    """Handle command errors"""
    if isinstance(error, commands.MissingRequiredArgument):
        await ctx.send("Please provide a query! Usage: `$ai your question here`")
    elif isinstance (error, commands.CommandNotFound):
        pass
    else:
        await ctx.send(f"An error occurred: {str(error)}")

if __name__ == '__main__':
    discord_token = os.getenv("DISCORD_BOT_TOKEN1")
    if not discord_token:
        print("Error: DISCORD_BOT_TOKEN not found in environment variables!")
    else:
        bot.run(discord_token)