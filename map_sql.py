import os
import requests
import json

from dotenv import load_dotenv


def update():
    load_dotenv()

    print('fetching map.sql')
    map_sql = requests.get(os.getenv('MAPSQL_URL'))
    villages = map_sql.content.decode().split('\n')
    print('map.sql fetched, length {}'.format(len(villages)))
    village_data = {}
    ally_data = {}
    for village in villages:
        first_numbers = village[30:village.find('\'')-1].split(',')
        rest = village[village.find('\''):].split('\'')
        if len(first_numbers) == 5 and len(rest) == 7:
            if not rest[3].lower() in village_data.keys():
                village_data[rest[3].lower()] = {}
            village_data[rest[3].lower()][rest[1].replace("’", "'")] = {
                "x_coord": first_numbers[1], "y_coord": first_numbers[2]
            }
            village_hash = first_numbers[1] + ";" + first_numbers[2]
            ally_data[village_hash.replace('–', '-')] = rest[5]
    js = json.dumps(village_data, ensure_ascii=False)
    file = open('data/village_data.json', 'w+', encoding='utf8')
    file.write(js)
    file.close()
    allys = json.dumps(ally_data, ensure_ascii=False)
    file = open('data/ally_data.json', 'w+', encoding='utf8')
    file.write(allys)
    file.close()

def main():
    update()

if __name__ == "__main__":
    main()
