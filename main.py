import telebot

bot = telebot.Telebot("6071972510:AAGvVLoVorrlJ6VJJkgXJWj4X92ISqM9WoI")

@bot.message_handler(content_types=['text'])
def get_text_messages(message):
    if message.text=='Привет':
        bot.send_message(message.from_user.id, "Привет, на какой день недели ты хочешь узнать домашнее задание?")
    elif message.text == "/help":
        bot.send_message(message.from_user.id, "Напиши Привет")
    else:
        bot.send_message(message.from_user.id, "Я тебя не понимаю, напиши /help")

bot.polling(none_stop=True, interval = 0)        