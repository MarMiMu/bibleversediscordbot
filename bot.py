import discord
from discord.ext import commands
import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("token")
function_url = os.getenv("function-url")
function_key = os.getenv("function-key")

intents = discord.Intents.default()
intents.message_content = True
intents.messages = True
bot = commands.Bot(command_prefix='!', intents=intents)

@bot.command(name='verse', help='Responds with a random verse from the Bible')
async def send_random_verse(ctx):
    verse = get_random_verse()
    message = f"{verse['reference']} - {verse['text']}"
    await ctx.send(message)

def get_random_verse():
    headers = {
        "x-functions-key": function_key
    }
    response = requests.get(function_url, headers=headers)
    if response.status_code == 200:
        quote = response.json()
    else:
        quote = {"reference": "Unknown", "text": "No verse found."}
    return quote

bot.run(token)
