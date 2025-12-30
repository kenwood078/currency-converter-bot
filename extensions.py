import requests
import json
from config import SUPP_CURRENCIES


class APIException(Exception):
	pass


class CurrencyConverter:
	@staticmethod
	def get_price(quote: str, base: str, amount: str):
		if quote == base:
			raise APIException(f'Невозможно перевести одинаковые валюты {base}')

		try:
			quote_ticker = SUPP_CURRENCIES[quote]
		except KeyError:
			raise APIException(f'Не удалось обработать валюту {quote}')

		try:
			base_ticker = SUPP_CURRENCIES[base]
		except KeyError:
			raise APIException(f'Не удалось обработать валюту {base}')

		try:
			amount = float(amount)
			if amount <= 0:
				raise APIException("Количество должно быть больше 0")

			elif amount > 1000000:
				raise APIException("Слишком большое количество")

		except ValueError:
			raise APIException(f'Не удалось обработать количество {amount}')

		r = requests.get(f'https://min-api.cryptocompare.com/data/price?'
						 f'fsym={quote_ticker}&tsyms={base_ticker}', timeout=5)

		if r.status_code != 200:
			raise APIException(f'API недоступен. Код ошибки: {r.status_code}')

		course = json.loads(r.content)[SUPP_CURRENCIES[base]]
		total_base = round(course * amount, 4)

		return total_base
