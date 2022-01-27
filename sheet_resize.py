import gspread
import os
from dotenv import load_dotenv

load_dotenv()

sheets = gspread.service_account(filename='private/sheets_service_account.json')
sheet = sheets.open(os.getenv('SHEET_NAME'))
worksheet = sheet.worksheet(os.getenv('TAB_NAME'))

worksheet.resize(rows=100000)
