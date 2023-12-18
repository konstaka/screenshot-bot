import discord
import os
import io
import filetype
import requests
import json
# import gspread
import random
import math

from dotenv import load_dotenv
from google.cloud import vision
from datetime import date
from datetime import datetime
from datetime import timedelta
from dateutil import tz

import map_sql

load_dotenv()
intents = discord.Intents.default()
intents.message_content = True
client = discord.Client(intents=intents)
vision_client = vision.ImageAnnotatorClient()
# sheets = gspread.service_account(filename='private/sheets_service_account.json')
# sheet = sheets.open(os.getenv('SHEET_NAME'))
# worksheet = sheet.worksheet(os.getenv('TAB_NAME'))
# sheet2 = sheets.open(os.getenv('SHEET2_NAME'))
# worksheet2 = sheet2.worksheet('Paste IKEA')
# sheet3 = sheets.open(os.getenv('SHEET3_NAME'))
# worksheet3 = sheet3.worksheet('Paste Attacks ')

file = open('data/village_data.json')
village_data = json.load(file)

allyfile = open('data/ally_data.json')
ally_data = json.load(allyfile)

# roster_file = open('data/roster.json')
# roster = json.load(roster_file)

# barcodes_to_names_file = open('data/barcodes_to_names.json')
# barcodes_to_names = json.load(barcodes_to_names_file)


async def help_msg(message):
    await message.channel.send('Welcome to Barcode Brothers. Commands:\n\
    !help - display this info\n\
    !register - get yourself a barcode\n\
    !update - edit player data\n\
    !whois <name> - check a name or a barcode\n\
    !roster - display the whole alliance\n\
    !closest - display the whole alliance, sorted by capital distance from a given square\n\
    !incoming, !addvillage - defcoord commands, ask for explanation\n\
    !map_update - try me')

@client.event
async def on_ready():
    print('We have logged in as {0.user}'.format(client))


@client.event
async def on_message(message):
    if message.author == client.user:
        return
    if str(message.author.id) != os.getenv('OWNER'):
        if (not message.guild) or (str(message.guild.id) not in os.getenv('ALLOWED_SERVERS').split(',')):
            return
    if message.content.lower().startswith('!incoming'):
        await process(message)
    if message.content.lower().startswith('!addvillage'):
        await addvillage(message)
    # if message.content.lower().startswith('!roster'):
    #     await list_players(message)
    # if message.content.lower().startswith('!register'):
    #     await register_player(message)
    # if message.content.lower().startswith('!update'):
    #     await update_player(message)
    # if message.content.lower().startswith('!whois'):
    #     await translate(message)
    if (message.content.lower().startswith('!help')):
        await help_msg(message)
    # if (message.content.lower().startswith('!closest')):
    #     await closest(message)
    if message.content.lower().startswith('!map_update'):
        if str(message.author.id) == os.getenv('OWNER'):
            map_sql.update()
            await message.channel.send('updated')
        else:
            await message.channel.send('who tf are you')


@client.event
async def on_message_edit(old_message, message):
    if message.author == client.user:
        return
    if str(message.author.id) != os.getenv('OWNER'):
        if (not message.guild) or (str(message.guild.id) not in os.getenv('ALLOWED_SERVERS').split(',')):
            return
    if message.content.lower().startswith('!incoming'):
        await process(message)
    if message.content.lower().startswith('!addvillage'):
        await addvillage(message)
    # if message.content.lower().startswith('!roster'):
    #     await list_players(message)
    # if message.content.lower().startswith('!register'):
    #     await register_player(message)
    # if message.content.lower().startswith('!update'):
    #     await update_player(message)
    # if message.content.lower().startswith('!whois'):
    #     await translate(message)
    if (message.content.lower().startswith('!help')):
        await help_msg(message)
    # if (message.content.lower().startswith('!closest')):
    #     await closest(message)
    if message.content.lower().startswith('!map_update'):
        if str(message.author.id) == os.getenv('OWNER'):
            map_sql.update()
            await message.channel.send('updated')
        else:
            await message.channel.send('who tf are you')


@client.event
async def on_reaction_add(reaction, user):
    if user == client.user:
        return

    guild = reaction.message.guild
    if guild:
        role_id_match = False
        allowed_role_ids = os.getenv('ALLOWED_ROLES').split(',')
        for role in user.roles:
            if '{}'.format(role.id) in allowed_role_ids:
                role_id_match = True
                break

    if reaction.emoji == '🆘':
        if not role_id_match:
            await reaction.remove(user)
            return
        await reaction.clear()
        await reaction.message.add_reaction('✅')

    if reaction.emoji == '✅':
        if not role_id_match:
            await reaction.remove(user)
            return
        await reaction.clear()
        await reaction.message.add_reaction('🆘')


# def random_n_chars(n):
#     chars = ''
#     for m in range(n):
#         num = random.randint(100000, 199999)
#         if num % 2 == 0:
#             chars += 'l'
#         else:
#             chars += 'I'
#     return chars


# def new_barcode():
#     barcode = ''
#     timeout_counter = 0
#     while True:
#         timeout_counter += 1
#         barcode = 'l{}l'.format(random_n_chars(5)) + \
#             'l{}l'.format(random_n_chars(5))
#         if barcode not in barcodes_to_names.keys():
#             break
#         if timeout_counter == 1024:
#             break
#     return barcode


# async def translate(message):
#     search = message.content[message.content.find(' ')+1:].strip()
#     if search in barcodes_to_names.keys():
#         search = barcodes_to_names[search]
#         await message.channel.send(search + ' - ' + roster[search]['barcode'] + ' - ' + roster[search]['type'] + ': ' + roster[search]['players'])
#     else:
#         accounts = []
#         for account_name in roster.keys():
#             acc_string = account_name + ' - ' + \
#                 roster[account_name]['barcode'] + ' - ' + \
#                 roster[account_name]['type'] + ': ' + \
#                 roster[account_name]['players']
#             if account_name.lower().startswith(search.lower()):
#                 accounts.append(acc_string)
#                 continue
#             for player_name in roster[account_name]['players'].split(' '):
#                 if player_name.lower().startswith(search.lower()):
#                     accounts.append(acc_string)
#         await message.channel.send('\n'.join(accounts))


# def is_off(account):
#     return 'off' in roster[account]['type'].lower()


# def is_hybrid(account):
#     return 'hybrid' in roster[account]['type'].lower()


# def is_ghost(account):
#     return 'ghost' in roster[account]['type'].lower()


# def is_def(account):
#     return 'def' in roster[account]['type'].lower()


# async def list_players(message):
#     offs = []
#     hybrids = []
#     defs = []
#     techs = []
#     for account in roster.keys():
#         acc_string = account + ' - ' + \
#             roster[account]['barcode'] + ' - ' + \
#             roster[account]['type'] + ': ' + roster[account]['players']
#         if is_off(account):
#             offs.append(acc_string)
#         elif is_hybrid(account) or is_ghost(account):
#             hybrids.append(acc_string)
#         elif is_def(account):
#             defs.append(acc_string)
#         else:
#             techs.append(acc_string)
#     await message.channel.send('🗡 OFF 🗡\n' + '\n'.join(sorted(offs)))
#     await message.channel.send('🏹 HYBRID/GHOST 🏹\n' + '\n'.join(sorted(hybrids)))
#     await message.channel.send('🛡 DEF 🛡\n' + '\n'.join(sorted(defs)))
#     await message.channel.send('🔨 TECH 🔨\n' + '\n'.join(sorted(techs)))


# async def closest(message):
#     content = message.content.split(' ')
#     if len(content) != 3:
#         await message.channel.send('syntax:')
#         await message.channel.send('!closest x y')
#         return

#     x1 = int(content[1])
#     y1 = int(content[2])

#     def sortByDistance(key):
#         if 'capital' in roster[key].keys():
#             capital = roster[key]['capital']
#         else:
#             capital = {'x': 0, 'y': 0}
#         return distance(x1, y1, capital['x'], capital['y'])

#     sortedRoster = sorted(roster.copy().keys(), key=sortByDistance)

#     offs = []
#     hybrids = []
#     defs = []
#     techs = []

#     for account in sortedRoster:
#         if 'capital' in roster[account].keys():
#             x2 = roster[account]['capital']['x']
#             y2 = roster[account]['capital']['y']
#         else:
#             x2 = 0
#             y2 = 0
#         dist = distance(x1, y1, x2, y2)
#         acc_string = 'Distance (' + str(x2) + '|' + str(y2) + '): ' + "{:.1f}".format(dist) + ' - ' + account + ' - ' + \
#             roster[account]['barcode'] + ' - ' + \
#             roster[account]['type'] + ': ' + roster[account]['players']
#         if is_off(account):
#             offs.append(acc_string)
#         elif is_hybrid(account) or is_ghost(account):
#             hybrids.append(acc_string)
#         elif is_def(account):
#             defs.append(acc_string)
#         else:
#             techs.append(acc_string)

#     await message.channel.send('🗡 OFF 🗡\n' + '\n'.join(offs))
#     await message.channel.send('🏹 HYBRID/GHOST 🏹\n' + '\n'.join(hybrids))
#     await message.channel.send('🛡 DEF 🛡\n' + '\n'.join(defs))
#     await message.channel.send('🔨 TECH 🔨\n' + '\n'.join(techs))


# async def update_player(message):
#     content = message.content.split('\n')
#     if len(content) < 5:
#         await message.channel.send('syntax:')
#         await message.channel.send('!update barcode (lIIIIIllIlllIl)\naccount_name (SPANK YOU)\naccount_type (Teuton Off)\nplayers\ncapitalX capitalY (-25 -37)')
#         return
#     barcode = content[0][content[0].find(' ')+1:]
#     account_name = content[1]
#     type = content[2]
#     players = content[3]
#     capital = content[4].split(' ')
#     new_account = {}
#     new_account['barcode'] = barcode
#     new_account['type'] = type
#     new_account['players'] = players
#     new_account['capital'] = {
#         'x': int(capital[0]),
#         'y': int(capital[1])
#     }
#     old_name = barcodes_to_names[barcode]
#     if old_name in roster:
#         del roster[old_name]
#     roster[account_name] = new_account
#     json1 = json.dumps(roster)
#     file1 = open('data/roster.json', 'w+')
#     file1.write(json1)
#     barcodes_to_names[barcode] = account_name
#     json2 = json.dumps(barcodes_to_names)
#     file2 = open('data/barcodes_to_names.json', 'w+')
#     file2.write(json2)
#     print('updated:')
#     print(roster[account_name])
#     await message.channel.send(account_name + ' - ' + barcode + ' - ' + type + ': ' + players)


# async def register_player(message):
#     content = message.content.split('\n')
#     if len(content) < 4:
#         await message.channel.send('syntax:')
#         await message.channel.send('!register account_name (SPANK YOU)\naccount_type (TEUTON OFF)\nplayers\ncapitalX capitalY (-25 -37)')
#         return
#     account = content[0][content[0].find(' ')+1:]
#     type = content[1]
#     players = content[2]
#     capital = content[3].split(' ')
#     barcode = new_barcode()
#     roster[account] = {}
#     roster[account]['barcode'] = barcode
#     roster[account]['type'] = type
#     roster[account]['players'] = players
#     roster[account]['capital'] = {
#         'x': int(capital[0]),
#         'y': int(capital[1])
#     }
#     json1 = json.dumps(roster)
#     file1 = open('data/roster.json', 'w+')
#     file1.write(json1)
#     barcodes_to_names[barcode] = account
#     json2 = json.dumps(barcodes_to_names)
#     file2 = open('data/barcodes_to_names.json', 'w+')
#     file2.write(json2)
#     print('registered:')
#     print(roster[account])
#     await message.channel.send(account + ' - ' + barcode + ' - ' + type + ': ' + players)


def time_now():
    return datetime.now(tz=tz.gettz(os.getenv("ST_TIMEZONE")))


async def process(message):
    content = message.content[message.content.find(' ')+1:]
    account_name = content
    comment_text = '--'
    if '\n' in content:
        account_name = content.split('\n')[0]
        comment_text = content.split('\n')[1]
    if (len(account_name) <= 1):
        await message.channel.send('no account provided')
        return

    # for name_candidate in roster.keys():
    #     if account_name.strip().lower() == name_candidate.lower():
    #         print('converting to barcode')
    #         account_name = roster[name_candidate]['barcode']
    #         break

    if account_name.strip().lower() not in village_data.keys():
        await message.channel.send('account not found')
        return

    if len(message.attachments) <= 0:
        await message.channel.send('no image attached')
        return
    if message.attachments[0].size > 10000000:
        await message.channel.send('image too big')
        return
    img = await message.attachments[0].read()
    kind = filetype.guess(img)
    if not 'image' in kind.mime:
        await message.channel.send('not an image')
        return

    ocr_response = handle_image(account_name, message.attachments[0].url)


    channel_rows, json_rows = await parse_string_to_sheets_csv(
        message,
        account_name,
        comment_text,
        ocr_response.full_text_annotation.text        
    )

    print(channel_rows)
    print(json_rows)

    #channel_response = '\n'.join(channel_rows)
    #msg = await message.channel.send(channel_response)
    #await msg.add_reaction('🆘')

    # await post_sheets(worksheet, json_rows)
    # await post_sheets(worksheet2, json_rows)
    # await post_sheets(worksheet3, json_rows)


def handle_image(account_name, url):
    print('handling')
    print(account_name)
    print(url)
    res = requests.get(url, stream=True)
    content = io.BytesIO(res.content).read()
    img = vision.Image(content=content)
    ocr_response = vision_client.text_detection(img)
    # print(ocr_response)
    #print ('done')
    return ocr_response

async def parse_string_to_sheets_csv(message, account_name, comment_text, ocr_text):
    #print(ocr_text)
    

    lines = list(filter(lambda x: x not in [
                 '?', 'Arrival', 'Troops'], ocr_text.split('\n')))
    
    coordinates = [x for x in lines if '(' and ')' in x]
    travel_times = [x for x in lines if 'in ' in x]
    landing_times = [x for x in lines if 'at ' in x]
    attackers = [x for x in lines if ' attacks ' in x]
    #print(coordinates)
    #print(travel_times)
    #print(landing_times)
    #print(attackers)
    #print(lines)

    #while True:

    json_rows = []
    wave_counts = {}   
    for i in range(len(attackers)):
        
        displayed_name = account_name.strip()
    
        #coordinates = []
        #attacking_players = []
        #for entry in lines_unique:
            #if '(' and ')' in entry:
                #coordinates.append(entry)
            #if ' attacks ' in entry:
                #attacks = entry.split(' attacks ')
                #attacking_players.append(attacks[0])
                #target_village = attacks[1]
            #if ' raids ' in entry:
                #await message.add_reaction('🇫')
                #await message.add_reaction('🇦')
                #await message.add_reaction('🇷')
                #await message.add_reaction('🇲')
           


    
        #attacker_village = lines.pop(0)
        #if not attacker_village:
            #break
        #if 'Troops in this village and its oases' in attacker_village:
            #break
        #if 'Incoming troops' in attacker_village:
            #continue
        
        #coords = lines.pop(0)
        #travel_hours_in = lines.pop(0)
        #event_line = lines.pop(0)
        #landing_time = lines.pop(-1).split('at')[1].strip()      
        
        #while ' reinforces ' not in event_line and ' attacks ' not in event_line and ' raids ' not in event_line:
            #break

        #if ' reinforces ' in event_line or ' raids ' in event_line:

           # if ' raids ' in event_line:                
                #await message.add_reaction('🇫')
                #await message.add_reaction('🇦')
                #await message.add_reaction('🇷')
                #await message.add_reaction('🇲')
            
            #travel_hours_in = lines.pop(0)
            #while 'in' not in travel_hours_in:
                #travel_hours_in = lines.pop(0)
            #lines.pop(0)
            #continue

        #if ' attacks ' not in event_line and ' attacks ' in attacker_village:
            # it was probably coords, put it back.
            # most probable cause: attacker village read after event line
            #lines.insert(0, event_line)
            #event_line = attacker_village
            #print("Huh")

        attacks = attackers[i].split(' attacks ')
        attacking_player = attacks[0]
        target_village = attacks[1]

        if target_village not in village_data[account_name.strip().lower()].keys():
            return ['target village not found'], []

        coords = coordinates[i]
        #coords = lines.pop(0)
        #while '(' not in coords and ')' not in coords:
            #coords = lines.pop(0)
        # Hacky monkeypatch to catch the one violating x-coord..
        if '|' not in coords and (coords.startswith('-91') or coords.startswith('–91')):
            attacker_x = '-9'
            attacker_y = coords[2:].replace(')', '').strip().replace('–', '-')
        elif '|' not in coords:            
            if '/' in coords:
                coords = coords.split('/')
                attacker_x = coords[0].replace('(', '').strip().replace('–', '-')
                attacker_y = coords[1].replace(')', '').strip().replace('–', '-')
            else:
                print("Coordinates invalid, fix pls: {}".format(coords))
                break
        else:
            coords = coords.split('|')
            attacker_x = coords[0].replace('(', '').strip().replace('–', '-')
            attacker_y = coords[1].replace(')', '').strip().replace('–', '-')

        #travel_hours_in = lines.pop(0)
        #while 'in' not in travel_hours_in:
            #travel_hours_in = lines.pop(0)
        travel_hours_in = travel_times[i]        
        travel_hours_in = travel_hours_in.split(':')[0].split(':')[0]
        #travel_hours_in = travel_hours_in.split(':')[0]
        travel_hours = int(travel_hours_in.split('in')[1].strip())
            
        landing_time = landing_times[i].split('at')[1].strip()   
        landing_date = date.today()
        
        landing_time_obj = datetime.strptime(
            landing_date.strftime(
                '%d.%m.%Y ') + landing_time.replace('.', ':'), '%d.%m.%Y %H:%M:%S'
        ).replace(tzinfo=tz.gettz(os.getenv("ST_TIMEZONE")))
        while travel_hours >= 24:
            landing_date = landing_date + timedelta(days=1)
            travel_hours = travel_hours - 24
        if (time_now() - landing_time_obj).total_seconds() > 0:
            landing_date = landing_date + timedelta(days=1)

        
        #if displayed_name in barcodes_to_names.keys():
            #displayed_name = barcodes_to_names[displayed_name]

        row = {
            'landing_time': landing_date.strftime('%d.%m.%Y/') + landing_time.replace('.', ':'),
            'target_name': displayed_name,
            'target_x': village_data[account_name.strip().lower()][target_village]['x_coord'],
            'target_y': village_data[account_name.strip().lower()][target_village]['y_coord'],
            'attacking_player': attacking_player,
            'attacker_x': attacker_x,
            'attacker_y': attacker_y,
        }
        
        row_hash = row['landing_time']\
            + ';' + row['target_x']\
            + ';' + row['target_y']\
            + ';' + row['attacker_x']\
            + ';' + row['attacker_y']
        if row_hash not in wave_counts:
            wave_counts[row_hash] = 0
            json_rows.append(row)
        wave_counts[row_hash] = wave_counts[row_hash] + 1
       
       
        #print(rows)        
        channel_rows = []
        for json_row in json_rows:
            row_hash = json_row['landing_time']\
                + ';' + json_row['target_x']\
                + ';' + json_row['target_y']\
                + ';' + json_row['attacker_x']\
                + ';' + json_row['attacker_y']
            json_row['waves'] = '{}'.format(wave_counts[row_hash])
            json_row['comment_text'] = comment_text
            attacker_hash = json_row['attacker_x'] + ";" + json_row['attacker_y']
            attacker_hash = attacker_hash.replace('–', '-')
            attacker_ally = ''
            if attacker_hash in ally_data.keys():
                attacker_ally = ally_data[attacker_hash]
            target_hash = json_row['target_x'] + ";" + json_row['target_y']
            target_hash = target_hash.replace('–', '-')
            channel_row = json_row['landing_time']\
                + ' ' + '{}'.format(json_row['waves'])\
                + ' ' + json_row['attacking_player'] + '/[' + attacker_ally + ']/(' + json_row['attacker_x'] + '\|' + json_row['attacker_y'] + ')'\
                + ' ' + json_row['attacker_x']\
                + ' ' + json_row['attacker_y']\
                + ' ' + json_row['target_name'] + '/[' + ally_data[target_hash] + ']/(' + json_row['target_x'] + '\|' + json_row['target_y'] + ')'\
                + ' ' + json_row['target_x']\
                + ' ' + json_row['target_y']\
                + ' ' + json_row['comment_text']\
                + ' ' + time_now().strftime('%d.%m.%Y/%H:%M')
            #print(channel_row)
            channel_rows.append(channel_row)


    return channel_rows, json_rows


async def addvillage(message):
    content = message.content.split('\n')
    if len(content) < 3:
        await message.channel.send('syntax:')
        await message.channel.send('!addvillage account_name\nvillage_name\nx_coord y_coord alliance')
        return

    name_row = content[0].split(' ')
    if len(name_row) < 2:
        await message.channel.send('syntax:')
        await message.channel.send(
            '!addvillage account_name\nvillage_name\nx_coord y_coord alliance'
        )
        return
    account_name = ' '.join(name_row[1:])

    village_name = content[1].strip()
    if len(village_name) < 1:
        await message.channel.send('syntax:')
        await message.channel.send(
            '!addvillage account_name\nvillage_name\nx_coord y_coord alliance'
        )
        return

    info_row = content[2].split(' ')
    if len(info_row) < 3:
        await message.channel.send('syntax:')
        await message.channel.send(
            '!addvillage account_name\nvillage_name\nx_coord y_coord alliance'
        )
        return
    x_coord = info_row[0]
    y_coord = info_row[1]
    alliance = ' '.join(info_row[2:])

    global village_data
    global ally_data

    if account_name.lower() not in village_data.keys():
        await message.channel.send('account not found')
        return

    village_data[account_name.lower()][village_name] = {
        'x_coord': x_coord,
        'y_coord': y_coord
    }

    village_hash = x_coord + ';' + y_coord
    village_hash = village_hash.replace('–', '-')
    ally_data[village_hash] = alliance

    js = json.dumps(village_data)
    file = open('data/village_data.json', 'w+')
    file.write(js)
    file.close()

    allys = json.dumps(ally_data)
    file = open('data/ally_data.json', 'w+')
    file.write(allys)
    file.close()

    await message.channel.send('village added')


# async def post_sheets(sheet_tab, json_rows):
#     mapped_rows = list(map(json_to_sheet_values, json_rows))
#     print(mapped_rows)
#     sheet_tab.add_rows(len(mapped_rows))
#     next_free_row = len(sheet_tab.get_all_values()) + 1
#     print(next_free_row)
#     sheet_tab.update(
#         f'A{next_free_row}:J{next_free_row + len(mapped_rows)}', mapped_rows, raw=False)


# def json_to_sheet_values(json_row):
#     row = []
#     attacker_hash = json_row['attacker_x'] + ";" + json_row['attacker_y']
#     attacker_hash = attacker_hash.replace('–', '-')
#     attacker_ally = ''
#     if attacker_hash in ally_data.keys():
#         attacker_ally = ally_data[attacker_hash]
#     target_hash = json_row['target_x'] + ";" + json_row['target_y']
#     target_hash = target_hash.replace('–', '-')
#     row.append(datetime.strptime(
#         json_row['landing_time'], '%d.%m.%Y/%H:%M:%S').strftime('%Y-%m-%d %H.%M.%S'))
#     row.append(json_row['waves'])
#     row.append(json_row['attacking_player'] + ' [' + attacker_ally +
#                '] (' + json_row['attacker_x'] + '|' + json_row['attacker_y'] + ')')
#     row.append(json_row['attacker_x'].replace('-', '−'))
#     row.append(json_row['attacker_y'].replace('-', '−'))
#     row.append(json_row['target_name'] + ' [' + ally_data[target_hash] +
#                '] (' + json_row['target_x'] + '|' + json_row['target_y'] + ')')
#     row.append(json_row['target_x'].replace('-', '−'))
#     row.append(json_row['target_y'].replace('-', '−'))
#     row.append(json_row['comment_text'])
#     row.append(time_now().strftime('%Y-%m-%d %H.%M.%S'))
#     return row


def distance(x1, y1, x2, y2, width=401):
    distX = min(abs(x1 - x2), width - abs(x1 - x2))
    distY = min(abs(y1 - y2), width - abs(y1 - y2))
    dist = math.sqrt(distX**2 + distY**2)
    return dist


client.run(os.getenv('DISCORD_TOKEN'))
