import os
from dotenv import load_dotenv

load_dotenv()

TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
COINDESK_API_TOKEN = os.getenv('COINDESK_API_TOKEN')

SUPP_CURRENCIES = {
	'биткоин': 'BTC',
	'эфириум': 'ETH',
	'доллар': 'USD',
	'рубль': 'RUB',
	'евро': 'EUR',
	'юань': 'CNY'
}
