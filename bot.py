import discord
from discord import app_commands
from discord.ext import commands
from dotenv import load_dotenv
import os

# Load .env file
load_dotenv()

TOKEN = os.getenv("TOKEN")

# Bot setup
intents = discord.Intents.default()

bot = commands.Bot(
    command_prefix="!",
    intents=intents
)

# When bot turns on
@bot.event
async def on_ready():
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} command(s)")
    except Exception as e:
        print(e)

    print(f"Logged in as {bot.user}")

# /entry command
@bot.tree.command(name="entry", description="Trading entry calculator")
@app_commands.describe(
    entry="Entry price",
    stop="Stop loss price",
    target="Target price"
)
async def entry(
    interaction: discord.Interaction,
    entry: float,
    stop: float,
    target: float
):
    risk = round(entry - stop, 4)
    reward = round(target - entry, 4)

    if risk <= 0:
        await interaction.response.send_message(
            "Stop must be below entry price.",
            ephemeral=True
        )
        return

    rr = round(reward / risk, 2)

    message = (
        f"📈 **Trade Setup**\n\n"
        f"Entry: `{entry}`\n"
        f"Stop: `{stop}`\n"
        f"Target: `{target}`\n\n"
        f"Risk Per Share: `{risk}`\n"
        f"Reward Per Share: `{reward}`\n"
        f"Risk/Reward Ratio: `1:{rr}`"
    )

    await interaction.response.send_message(message)

# Run bot
bot.run(TOKEN)