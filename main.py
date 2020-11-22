import discord
import os
import io
import filetype
import requests

from dotenv import load_dotenv
from google.cloud import vision
from discord.utils import get

load_dotenv()

client = discord.Client()

vision_client = vision.ImageAnnotatorClient()

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if not message.content.startswith('$incoming'):
        return

    message_parts = message.content.split(' ')
    if (len(message_parts) <= 1):
        print('no account provided')
        return
    account_name = message_parts[1]

    if len(message.attachments) <= 0:
        print('no image attached')
        return
    if message.attachments[0].size > 10000000:
        print('image too big')
        return
    img = await message.attachments[0].read()
    kind = filetype.guess(img)
    if not 'image' in kind.mime:
        print('not an image')
        return

    ocr_response = handle_image(account_name, message.attachments[0].url)

    await message.channel.send('Incoming attacks:')
    await message.channel.send(parse_string_to_sheets_csv(ocr_response.full_text_annotation.text))


def handle_image(account_name, url):
    print('handling')
    print(account_name)
    print(url)
    res = requests.get(url, stream=True)
    content = io.BytesIO(res.content).read()
    img = vision.types.Image(content=content)
    ocr_response = vision_client.text_detection(img)
    print(ocr_response)
    print ('done')
    return ocr_response

def parse_string_to_sheets_csv(string):
    attacks = string.split('\n')
    return ''

client.run(os.getenv('DISCORD_TOKEN'))
