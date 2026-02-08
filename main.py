import os
import random
import discord
from discord.ext import commands
from discord.ui import View
aura_points = {}

# -------- BOT SETUP --------
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

# -------- EVENTS --------
@bot.event
async def on_ready():
    await bot.tree.sync()
    print("The bot is now ready for use!!!")
    print("-----------------------------")

# -------- TEXT COMMAND --------
@bot.command()
async def hello_text(ctx):
    await ctx.send("hello, I am the bot of destruction!")

# -------- SLASH HELLO --------
@bot.tree.command(name="hello", description="Say hello")
async def slash_hello(interaction: discord.Interaction):
    await interaction.response.send_message(
        "hello, I am the bot of destruction!"
    )

# -------- REIGEN COMMAND --------
@bot.tree.command(name="reigen", description="Use a random Reigen attack on someone")
async def slash_reigen(interaction: discord.Interaction, target: discord.Member):
    user = interaction.user

    attacks = [
        {
            "name": "SALT PUNCH",
            "gif": "https://c.tenor.com/VdKdGFUg7R8AAAAd/tenor.gif",
        },
        {
            "name": "HYPNOSIS PUNCH",
            "gif": "https://c.tenor.com/L9NshD6IL64AAAAd/tenor.gif",
        },
        {
            "name": "SELF DEFENCE RUSH",
            "gif": "https://c.tenor.com/jl1WONB-G-oAAAAd/tenor.gif",
        },
    ]

    choice = random.choice(attacks)

    embed = discord.Embed(
        description=f"{user.mention} used **{choice['name']}** on {target.mention}!"
    )
    embed.set_image(url=choice["gif"])

    await interaction.response.send_message(embed=embed)

# -------- RAGEQUIT COMMAND --------
@bot.tree.command(name="ragequit", description="When you've had enough")
async def slash_ragequit(interaction: discord.Interaction):
    user = interaction.user

    messages = [
        {
            "message": "Damn you!",
            "gif": "https://c.tenor.com/UDFJ5ym1d0QAAAAC/tenor.gif",
        },
        {
            "message": "That's it, I'm done.",
            "gif": "https://c.tenor.com/WZ2FaJkLXgcAAAAC/tenor.gif",
        },
        {
            "message": "This is the end!",
            "gif": "https://c.tenor.com/hCXL4SsfqHoAAAAd/tenor.gif",
        },
        {
            "message": "Shinzō wo sasageyo!",
            "gif": "https://c.tenor.com/4ws3HEkys2oAAAAC/tenor.gif",
        },
        {
            "message": "Dead noises…",
            "gif": "https://c.tenor.com/Oj522c8bKO8AAAAC/tenor.gif",
        },
    ]

    choice = random.choice(messages)

    embed = discord.Embed(
        description=f"{user.mention}'s final words: **{choice['message']}**"
    )
    embed.set_image(url=choice["gif"])

    await interaction.response.send_message(embed=embed)

# -------- SIGN NOTEBOOK COMMAND (FIXED GIF ORDER) --------
@bot.tree.command(name="sign_notebook", description="Sign the notebook!")
async def slash_sign_notebook(interaction: discord.Interaction):

    class SignView(View):
        @discord.ui.button(
            label="Sign the notebook?",
            style=discord.ButtonStyle.primary
        )
        async def sign_button(self, interaction: discord.Interaction, button: discord.ui.Button):
            presser = interaction.user

            # 1️⃣ Notebook signing gif (CORRECT)
            sign_embed = discord.Embed(
                description=f"It looks like I win… (@{presser.name})"
            )
            sign_embed.set_image(
                url="https://c.tenor.com/dh7w9uUChLkAAAAC/tenor.gif"
            )

            await interaction.response.send_message(embed=sign_embed)

            # 2️⃣ Death result gif (CORRECT)
            death_embed = discord.Embed(
                description=f"☠️ **{presser.name} has fallen** ☠️"
            )
            death_embed.set_image(
                url="https://c.tenor.com/mrsbkra-DwsAAAAC/tenor.gif"
            )

            await interaction.channel.send(embed=death_embed)

    embed = discord.Embed(description="📓 **Sign my notebook!**")
    embed.set_image(
        url="https://c.tenor.com/-tA7D6xBOFgAAAAC/tenor.gif"
    )

    await interaction.response.send_message(
        embed=embed,
        view=SignView()
    )
# -------- DISGUSTED COMMAND --------
@bot.tree.command(name="disgusted", description="Show your disgust toward someone")
async def slash_disgusted(interaction: discord.Interaction, target: discord.Member):
    user = interaction.user

    gifs = [
        "https://c.tenor.com/eXHBPrUFr0EAAAAC/tenor.gif",
        "https://c.tenor.com/xhzqq7h39OkAAAAC/tenor.gif",
        "https://c.tenor.com/ew7hDhIqUFkAAAAd/tenor.gif",
        "https://c.tenor.com/mKYFKtgAyK0AAAAd/tenor.gif",
        "https://c.tenor.com/1RZvWkdnmQUAAAAC/tenor.gif",
        "https://c.tenor.com/h_JBOEP4MYYAAAAd/tenor.gif",
    ]

    embed = discord.Embed(
        description=f"{user.mention} is disgusted by {target.mention}"
    )
    embed.set_image(url=random.choice(gifs))

    await interaction.response.send_message(embed=embed)
# -------- PUNCH COMMAND --------
@bot.tree.command(name="punch", description="Punch someone")
async def slash_punch(interaction: discord.Interaction, target: discord.Member):
    user = interaction.user

    gifs = [
        "https://c.tenor.com/54vXJe6Jj3kAAAAC/tenor.gif",
        "https://c.tenor.com/sgzZFnBVXCMAAAAd/tenor.gif",
        "https://c.tenor.com/BoYBoopIkBcAAAAd/tenor.gif",
        "https://c.tenor.com/yA_KtmPI1EMAAAAd/tenor.gif",
        "https://c.tenor.com/gmvdv-e1EhcAAAAC/tenor.gif",
        "https://c.tenor.com/jVeoj7B-OxEAAAAC/tenor.gif",
        "https://c.tenor.com/Ei9r9OT_mSsAAAAd/tenor.gif",
        "https://c.tenor.com/uYdlAlLkqysAAAAC/tenor.gif",
        "https://c.tenor.com/TjdM18POlUsAAAAC/tenor.gif",
        "https://c.tenor.com/uZ3qEPaTG28AAAAd/tenor.gif",
        "https://c.tenor.com/tQi_xtWCLK4AAAAC/tenor.gif",
        "https://c.tenor.com/ryr18mzxc5MAAAAd/tenor.gif",
        "https://c.tenor.com/bgc-_Af2WaAAAAAd/tenor.gif",
        "https://c.tenor.com/5ltsOqJY0wIAAAAd/tenor.gif",
        "https://c.tenor.com/SikTsBRxE-IAAAAC/tenor.gif",
        "https://c.tenor.com/2Zsub5hzAHAAAAAd/tenor.gif",
    ]

    embed = discord.Embed(
        description=f"{user.mention} punched {target.mention} 👊"
    )
    embed.set_image(url=random.choice(gifs))

    await interaction.response.send_message(embed=embed)

# -------- AURA FARM COMMAND --------
@bot.tree.command(name="aurafarm", description="Farm aura points")
async def slash_aurafarm(interaction: discord.Interaction):
    user = interaction.user

    gifs = [
        "https://c.tenor.com/mYmPTTNMpHIAAAAd/tenor.gif",
        "https://c.tenor.com/3DrH81ouuQkAAAAd/tenor.gif",
        "https://c.tenor.com/xBtAvsqNUhQAAAAd/tenor.gif",
        "https://c.tenor.com/0z52t2zZ1csAAAAd/tenor.gif",
        "https://c.tenor.com/8Xh4PQOnCiMAAAAd/tenor.gif",
        "https://c.tenor.com/iBqbg6QoPIUAAAAd/tenor.gif",
        "https://c.tenor.com/MLgOIb-r7N0AAAAC/tenor.gif",
        "https://c.tenor.com/IeIhUKbBqQEAAAAC/tenor.gif",
        "https://c.tenor.com/Qo-YO8aYpRIAAAAC/tenor.gif",
        "https://c.tenor.com/0p2_p5Q1_d0AAAAC/tenor.gif",
        "https://c.tenor.com/rpf-IH7xQJQAAAAd/tenor.gif",
        "https://c.tenor.com/IKJpYM1ilAcAAAAC/tenor.gif",
    ]

    gained = random.randint(5, 15)

    aura_points[user.id] = aura_points.get(user.id, 0) + gained
    total = aura_points[user.id]

    embed = discord.Embed(
        description=(
            f"{user.mention} is **aura farming** ✨\n\n"
            f"➕ Gained **{gained} aura**\n"
            f"🌟 Total Aura: **{total}**"
        )
    )
    embed.set_image(url=random.choice(gifs))

    await interaction.response.send_message(embed=embed)

# -------- RUN BOT --------
TOKEN = os.getenv("DISCORD_TOKEN")

if not TOKEN:
    raise RuntimeError("DISCORD_TOKEN environment variable not set")

bot.run(TOKEN)
