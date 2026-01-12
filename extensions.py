import requests
import json
from config import SUPP_CURRENCIES


class APIException(Exception):
	"""Исключение для ошибок API"""
	pass


class CurrencyConverter:
	@staticmethod
	def get_price(base: str, quote: str, amount: str) -> tuple[float, float]:
		"""Получить цену конвертации валюты и итоговую сумму"""
		if base == quote:
			raise APIException(f'Невозможно перевести одинаковые валюты - {quote}.')

		try:
			base_ticker = SUPP_CURRENCIES[base]
		except KeyError:
			raise APIException(f'Не удалось обработать валюту - {base}.\n'
							   f'Доступные валюты: {", ".join(SUPP_CURRENCIES.keys())}.')

		try:
			quote_ticker = SUPP_CURRENCIES[quote]
		except KeyError:
			raise APIException(f'Не удалось обработать валюту - {quote}.\n'
							   f'Доступные валюты: {", ".join(SUPP_CURRENCIES.keys())}.')

		try:
			amount = float(amount.replace(',', '.'))
			if amount <= 0.01 or amount >= 10000000:
				raise APIException("Количество валюты должно быть от 0.01 до 10000000.")

		except ValueError:
			raise APIException(f'Не удалось обработать количество валюты - {amount}.')

		try:
			r = requests.get(f'https://min-api.cryptocompare.com/data/price?'
							 f'fsym={base_ticker}&tsyms={quote_ticker}', timeout=5)

			if r.status_code != 200:
				raise APIException(f'API недоступен. Код ошибки: {r.status_code}.')

			course = json.loads(r.content)[quote_ticker]
			total_quote = round(course * amount, 4)

			return course, total_quote

		except json.JSONDecodeError:
			raise APIException('Ошибка обработки данных от сервера.')
		except requests.exceptions.Timeout:
			raise APIException('Превышено время ожидания ответа от сервера.')
		except requests.exceptions.RequestException as e:
			raise APIException(f'Ошибка соединения: {str(e)}')



	@staticmethod
	def get_rate(base: str) -> dict[str, float]:
		"""Получить курс валюты ко всем остальным"""
		try:
			base_ticker = SUPP_CURRENCIES[base]
		except KeyError:
			raise APIException(f'Не удалось обработать валюту - {base}.\n'
							   f'Доступные валюты: {', '.join(SUPP_CURRENCIES.keys())}.')

		other_tickers = [ticker for ticker in list(SUPP_CURRENCIES.values())
						 if ticker != base_ticker]
		try:
			r = requests.get(f'https://min-api.cryptocompare.com/data/price?'
							 f'fsym={base_ticker}&tsyms={','.join(other_tickers)}', timeout=5)
			if r.status_code != 200:
				raise APIException(f'API недоступен. Код ошибки: {r.status_code}.')

			return json.loads(r.content)

		except json.JSONDecodeError:
			raise APIException('Ошибка обработки данных от сервера.')
		except requests.exceptions.Timeout:
			raise APIException('Превышено время ожидания ответа от сервера.')
		except requests.exceptions.RequestException as e:
			raise APIException(f'Ошибка соединения: {str(e)}')