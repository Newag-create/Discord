from bot_logic import coin_toss 
from bot_logic import gen_pas
from bot_logic import emoi
import discord
# Zmienna intents przechowuje uprawnienia bota
intents = discord.Intents.default()
# Włączanie uprawnienia do czytania wiadomości
intents.message_content = True
# Tworzenie bota w zmiennej client i przekazanie mu uprawnień
client = discord.Client(intents=intents)
@client.event
async def on_ready():
    print(f'Zalogowaliśmy się jako {client.user}')

    for guild in client.guilds:
        for channel in guild.text_channels:
            if channel.name == "ogólny":
                await channel.send("Cześć wszystkim 😊")
                return

@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if message.content.startswith('$hello'):
        await message.channel.send("Cześć!")
    elif message.content.startswith('$bye'):
        await message.channel.send("\U0001f642")
    elif message.content.startswith('?haslo'):
        await message.channel.send("Twoje hasło: " + gen_pas(10))
    elif message.content.startswith('rzut moneta'):
        await message.channel.send("Wypadł/Wypadła " + coin_toss())
    elif message.content.startswith('emoj'):
        await message.channel.send(emoi())
    else:
        await message.channel.send(message.content)
client.run("TOKEN")