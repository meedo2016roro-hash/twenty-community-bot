import discord
from discord.ext import commands
import os

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f"TWENTY COMMUNITY is online: {bot.user}")

@bot.command()
@commands.has_permissions(administrator=True)
async def setup(ctx):
    guild = ctx.guild

    categories = {
        "📢 GENERAL | عام": [
            "welcome・ترحيب",
            "announcements・إعلانات",
            "general-chat・الشات-العام",
            "suggestions・اقتراحات"
        ],
        "🎮 COMMUNITY | المجتمع": [
            "gaming・الألعاب",
            "media・الصور-والمقاطع",
            "questions・الأسئلة"
        ],
        "🛠️ SUPPORT | الدعم": [
            "help・المساعدة",
            "tickets・التذاكر"
        ]
    }

    for category_name, channels in categories.items():
        category = await guild.create_category(category_name)
        for channel_name in channels:
            await guild.create_text_channel(
                channel_name,
                category=category
            )

    await ctx.send("✅ TWENTY COMMUNITY setup completed!")

bot.run(os.environ["DISCORD_TOKEN"])
