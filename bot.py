import discord
from discord.ext import commands

intents = discord.Intents.default()
intents.members = True
intents.message_content = True

bot = commands.Bot(command_prefix="!", intents=intents)

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user}')
    await bot.change_presence(activity=discord.Game(name="🛒 LA REID SHOP"))

@bot.event
async def on_member_join(member):
    channel = discord.utils.get(member.guild.text_channels, name="👋・welcome")

    if channel:
        embed = discord.Embed(
            description=f"👋 Welcome {member.mention} to **LA REID SHOP** — your digital gaming marketplace!",
            color=0xD1D3D4
        )

        embed.add_field(
            name="⭐ Welcome to **LA REID SHOP!**",
            value="Your go-to marketplace for **Valorant Points**, **Bundle Gifts**, and exclusive gaming deals — fast delivery, trusted service, and smooth transactions.",
            inline=False
        )

        embed.add_field(
            name="🛒 Start Exploring:",
            value=(
                "<#1506655308565708820>— Check our newest Valorant Point offers\n"
                "<#1506651371632328735> — Read reviews from satisfied customers\n"
                "<#1506653436316483745> — Place orders or get assistance anytime"
            ),
            inline=False
        )

        embed.set_image(
            url="https://cdn.discordapp.com/attachments/1276360510320934985/1506693162222096485/Gemini_Generated_Image_6zewz26zewz26zew_1.png?ex=6a0f30da&is=6a0ddf5a&hm=07ad3f68406557ae3f50732f12d205ff313c9d2a3b05eb21e850776dcd1354b3&"
        )

        embed.set_footer(
            text="LA REID SHOP"
        )

        await channel.send(embed=embed)
    role = discord.utils.get(member.guild.roles, name="🧱 Concrete Family")

    if role:
        await member.add_roles(role)

@bot.command()
async def ping(ctx):
    await ctx.send("🏓 Pong!")

@bot.command()
@commands.has_permissions(manage_messages=True)
async def clear(ctx, amount: int):
    await ctx.channel.purge(limit=amount + 1)

bot.run(os.getenv("MTUwNjY3Mzk0NTU1Mjc0ODU4NA.GORyRN.Ds_HNAb4EC2oVy82G33XkJZuZQwU7caNto_Bw4"))