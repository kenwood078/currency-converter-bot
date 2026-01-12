import telebot
from config import TELEGRAM_BOT_TOKEN, SUPP_CURRENCIES
from extensions import CurrencyConverter, APIException

bot = telebot.TeleBot(TELEGRAM_BOT_TOKEN)


@bot.message_handler(commands=['start', 'help'])
def help(message: telebot.types.Message):
	"""Обработчик команд /start и /help"""
	text = (
		'👋 *Привет! Я бот для конвертации валют.*\n\n'
		'*📌 Как пользоваться:*\n'
		'1. Введите запрос в формате:\n'
		'   `<валюта1> <валюта2 в которую переводить> <количество>`\n'
		'   Например: `евро рубль 100`\n\n'
		'2. Доступные команды:\n'
        '   /values - список доступных валют\n'
        '   /rate <валюта> - курс валюты ко всем остальным\n'
        '   /help или /start - эта справка\n\n'
	)
	bot.reply_to(message, text, parse_mode='Markdown')


@bot.message_handler(commands=['rate'])
def get_rate_handler(message: telebot.types.Message):
	"""Обработчик команды /rate"""
	try:
		values = message.text.strip().lower().split()
		if len(values) != 2:
			raise APIException('❌ Используйте: /rate <валюта>')
		base = values[1]
		data = CurrencyConverter.get_rate(base)

		response_text = f'📈 *Курс {base} к другим валютам*\n\n'
		for name, value in data.items():
			response_text += f'1 {base} = *{value:.7f} {name}*\n'
		bot.reply_to(message, response_text, parse_mode='Markdown')

	except APIException as e:
		bot.reply_to(message, f'⚠️ *Ошибка ввода:*\n{str(e)}', parse_mode='Markdown')
	except Exception as e:
		bot.reply_to(message, f'❌ *Произошла ошибка:*\n{str(e)}', parse_mode='Markdown')

@bot.message_handler(commands=['values'])
def values_handler(message: telebot.types.Message):
	"""Обработчик команды /values"""
	text = '💰 *Доступные валюты:*\n\n'
	for currency in SUPP_CURRENCIES.keys():
		text += f'• {currency.capitalize()}\n'
	text += '\n💡 Используйте названия на русском языке'

	bot.reply_to(message, text, parse_mode='Markdown')


@bot.message_handler(content_types=['text', ])
def convert_handler(message: telebot.types.Message):
	"""Обработчик конвертации валют"""
	try:
		values = message.text.strip().lower().split()

		if len(values) != 3:
			raise APIException('❌ Нужно 3 параметра:\n'
							   '`<валюта1> <валюта2 в которую переводим> <количество>`')

		base, quote, amount = values
		course, total_quote = CurrencyConverter.get_price(base, quote, amount)

	except APIException as e:
		bot.reply_to(message, f'Ошибка пользователя\n{e}')
	except Exception as e:
		bot.reply_to(message, f'Не удалось обработать команду\n{e}')
	else:
		text = (
			f'💱 *Результат конвертации:*\n\n'
			f'• {amount} {base} = *{total_quote:.4f} {quote}*\n\n'
			f'📈 Курс: 1 {base} = *{course} {quote}*'
		)

		bot.send_message(message.chat.id, text, parse_mode='Markdown')


if __name__ == '__main__':
    print('Telegram bot running...')
    bot.polling(non_stop=True, interval=0)