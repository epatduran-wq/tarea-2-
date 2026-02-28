import discord
from discord.ext import commands
from model import get_class
intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix='!', intents=intents)

@bot.command()
async def check(ctx):
    if ctx.message.attachments:
        for file in ctx.message.attachments:
            file_name = file.filename
            await file.save(f"img/{file_name}")
            await ctx.send(get_class(model_path="keras_model.h5",label_path="labels.txt",image_path=f"img/{file_name}"))
    else:
        await ctx.send("haz olvidado adjuntar una imagen😥")

bot.run("token")