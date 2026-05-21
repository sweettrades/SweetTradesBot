import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
import os

# Load token from .env
load_dotenv()
TOKEN = os.getenv("TOKEN")

# Bot setup
intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

# Bot online event
@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(e)

    print(f"Logged in as {bot.user}")

# /entry command
@bot.tree.command(name="entry", description="Calculate 64% pullback entry")
@app_commands.describe(
    start="Starting price",
    high="High price"
)
async def entry(
    interaction: discord.Interaction,
    start: float,
    high: float
):

    move = high - start
    pullback = move * 0.64
    entry_price = high - pullback

    message = (
        f"📈 **SweetTrades Entry Formula**\n\n"
        f"Start: `{start}`\n"
        f"High: `{high}`\n\n"
        f"Move: `{round(move, 4)}`\n"
        f"64% Pullback: `{round(pullback, 4)}`\n\n"
        f"🎯 Entry Price: `{round(entry_price, 4)}`"
    )

    await interaction.response.send_message(message)

# Run bot
bot.run(TOKEN)
