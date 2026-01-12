import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')

SUPP_CURRENCIES = {
	'биткоин': 'BTC',
	'эфириум': 'ETH',
	'доллар': 'USD',
	'рубль': 'RUB',
	'евро': 'EUR',
	'юань': 'CNY'
}