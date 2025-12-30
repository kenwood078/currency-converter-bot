import telebot
from config import TELEGRAM_BOT_TOKEN, SUPP_CURRENCIES
from extensions import CurrencyConverter, APIException

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)


@bot.message_handler(commands=['start', 'help'])
def help(message: telebot.types.Message):
	text = ('Для начала работы введите команду:\n'
			'<валюта> <валюта, в которую перевести> <сумма>\n'
			'Список всех доступных валют: /values')
	bot.reply_to(message, text)


@bot.message_handler(commands=['values'])
def values(message: telebot.types.Message):
	text = 'Доступные валюты:'
	for key in SUPP_CURRENCIES.keys():
		text = '\n'.join((text, key,))
	bot.reply_to(message, text)


@bot.message_handler(content_types=['text', ])
def convert(message: telebot.types.Message):
	try:
		values = message.text.strip().lower().split()
		if len(values) != 3:
			raise APIException('Нужно 3 параметра: валюта1 валюта2 сумма')
		quote, base, amount = values
		total_base = CurrencyConverter.get_price(quote, base, amount)
	except APIException as e:
		bot.reply_to(message, f'Ошибка пользователя\n{e}')
	except Exception as e:
		bot.reply_to(message, f'Не удалось обработать команду\n{e}')
	else:
		text = f'Цена {amount} {quote} в {base} - {total_base}'
		bot.send_message(message.chat.id, text)


bot.polling(non_stop=True)
