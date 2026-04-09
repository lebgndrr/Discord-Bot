import discord  
import time

print("==============================================")
print("  Soyez sûr que le bot est dans le serveur   ")
print("  et que les droits sont activés !           ")
print("==============================================")

TOKEN = input("Entrez le token de votre bot : ")
SERVEUR_ID = int(input("Entrez l'ID du serveur : "))
MESSAGE = input("Entrez le message à envoyer : ")

client = discord.Client(intents=discord.Intents.default())

@client.event()
async def on_ready():
    print(f"{client.user} est connecté !")


@client.event()
async def on_message(message):
    if message.author == client.user:
        return
    
    if message.content.startswith("!M"):
        await message.channel.send(MESSAGE)

client.run(TOKEN)


# Vous pouvez ajouter d'autres fonctionnalités.





