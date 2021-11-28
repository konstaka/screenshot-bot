import os
from dotenv import load_dotenv
from datetime import datetime
from dateutil import tz

load_dotenv()

def time_now():
    return datetime.now(tz=tz.gettz(os.getenv("ST_TIMEZONE")))

if __name__ == "__main__":
    print(time_now())
    print(datetime(2021, 6, 1, 2, 0, 0, tzinfo=tz.gettz("Europe/London")))
