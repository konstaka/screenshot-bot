import discord
import os
import io
import filetype
import requests
import json

from dotenv import load_dotenv
from google.cloud import vision
from datetime import date
from datetime import datetime
from datetime import timedelta

load_dotenv()
client = discord.Client()
vision_client = vision.ImageAnnotatorClient()

"""
print('fetching map.sql')
map_sql = requests.get(os.getenv('MAPSQL_URL'))
villages = map_sql.content.decode().split('\n')
print('map.sql fetched, length {}'.format(len(villages)))
village_data = {}
for village in villages:
    first_numbers = village[30:village.find('\'')-1].split(',')
    rest = village[village.find('\''):].split('\'')
    if len(first_numbers) == 5 and len(rest) == 7:
        if not rest[3] in village_data.keys():
            village_data[rest[3]] = {}
        village_data[rest[3]][rest[1]] = {"xCoord": first_numbers[1], "yCoord": first_numbers[2]}
json = json.dumps(village_data)
file = open('village_data.json', 'w+')
file.write(json)
file.close()
"""

file = open('village_data.json')
village_data = json.load(file)

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))

@client.event
async def on_message(message):
    if message.author == client.user:
        return

    if not message.content.startswith('!incoming'):
        return

    account_name = message.content[message.content.find(' ')+1:len(message.content)]
    if (len(account_name) <= 1):
        print('no account provided')
        return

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
    csv_rows = parse_string_to_sheets_csv(account_name, ocr_response.full_text_annotation.text)
    for row in csv_rows:
        await message.channel.send(row)


def handle_image(account_name, url):
    print('handling')
    print(account_name)
    print(url)
    res = requests.get(url, stream=True)
    content = io.BytesIO(res.content).read()
    img = vision.types.Image(content=content)
    ocr_response = vision_client.text_detection(img)
    #print(ocr_response)
    #print ('done')
    return ocr_response

def parse_string_to_sheets_csv(account_name, string):
    print(string)
    if account_name not in village_data.keys():
        print('account not found')
        return ['account not found']
    #print(village_data[account_name])
    lines = list(filter(lambda x: x not in ['?', 'Arrival', 'Troops'], string.split('\n')))
    print(lines)

    rows = []
    wave_counts = {}

    while True:
        attacker_village = lines.pop(0)
        if not attacker_village:
            break
        attacks = lines.pop(0).split(' attacks ')
        attacking_player = attacks[0]
        target_village = attacks[1]
        coords = lines.pop(0).split('|')
        attacker_x = coords[0].replace('(', '').strip().replace('–', '-')
        attacker_y = coords[1].replace(')', '').strip().replace('–', '-')
        travel_hours_in = lines.pop(0)
        while 'in' not in travel_hours_in:
            travel_hours_in = lines.pop(0)
        travel_hours_in = travel_hours_in.split(':')[0]
        travel_hours = int(travel_hours_in.split('in')[1].strip())
        landing_date = date.today()
        while travel_hours > 24:
            landing_date = landing_date + timedelta(days=1)
            travel_hours = travel_hours - 24
        landing_time = lines.pop(0).split('at')[1].strip()
        landing_time_obj = datetime.strptime(
            landing_date.strftime('%d.%m.%Y ') + landing_time, '%d.%m.%Y %H:%M:%S'
        )
        #print(landing_date)
        #print(landing_time)
        #print(landing_time_obj)
        # One hour difference from this machine to server time
        if (datetime.now() - timedelta(hours=1) - landing_time_obj).total_seconds() > 0:
            landing_date = landing_date + timedelta(days=1)
        if target_village in village_data[account_name].keys():
            row = {
                'landing_time': landing_time,
                'date': landing_date.strftime('%d.%m.'),
                'target_name': account_name,
                'target_x': village_data[account_name][target_village]['x_coord'],
                'target_y': village_data[account_name][target_village]['y_coord'],
                'attacking_player': attacking_player,
                'attacker_x': attacker_x,
                'attacker_y': attacker_y,
            }
            #print(row)
            row_hash = row['landing_time']\
                + ';' + row['date']\
                + ';' + row['target_x']\
                + ';' + row['target_y']\
                + ';' + row['attacker_x']\
                + ';' + row['attacker_y']
            if row_hash not in wave_counts:
                wave_counts[row_hash] = 0
                rows.append(row)
            wave_counts[row_hash] = wave_counts[row_hash] + 1

    #print(rows)
    #print(wave_counts)
    csv_rows = []
    for json_row in rows:
        row_hash = json_row['landing_time']\
            + ';' + json_row['date']\
            + ';' + json_row['target_x']\
            + ';' + json_row['target_y']\
            + ';' + json_row['attacker_x']\
            + ';' + json_row['attacker_y']
        csv_row = json_row['landing_time']\
            + ';' + json_row['date']\
            + ';' + json_row['target_name']\
            + ';' + json_row['target_x']\
            + ';' + json_row['target_y']\
            + ';' + json_row['attacking_player']\
            + ';' + '{}'.format(wave_counts[row_hash]) + 'x'\
            + ';' + json_row['attacker_x']\
            + ';' + json_row['attacker_y']\
            + ';' + (datetime.now() - timedelta(hours=1)).strftime('%H:%M:%S %d.%m.')
        print(csv_row)
        csv_rows.append(csv_row)
    return csv_rows

client.run(os.getenv('DISCORD_TOKEN'))
