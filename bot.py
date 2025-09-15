import telebot
from configs import *

bot = telebot.TeleBot(TOC)

def read(x):
    for key, value in days_subj.items():
        for i in range(len(value)): 
            if x in value[i]:
                if key[len(key)-5:] == "нечет":
                    ord = "Odd week"
                else:
                    ord = "Even week"
                name = key.split("_")[0]
                subj = value[i][0]
    file = f"..\\Project\\{ord}\\{name}\\{subj}.txt"
    with open (file, "r", encoding="utf_8") as Readfile:
        for record in Readfile:
            return record

@bot.message_handler(commands=['start'])
def start(message):
    markup = telebot.types.InlineKeyboardMarkup()
    markup.add(telebot.types.InlineKeyboardButton(text = "Четная неделя", callback_data = "чет"))
    markup.add(telebot.types.InlineKeyboardButton(text = "Нечетная неделя", callback_data = "нечет"))
    bot.send_message(message.chat.id, text = 'Укажи какая неделя тебя интересует W(^_^)W', reply_markup = markup)

@bot.callback_query_handler(func=lambda call:call.data.startswith("чет") or call.data.startswith("нечет"))
def week(call):
    markup = telebot.types.InlineKeyboardMarkup()
    for key, value in days_callback.items():
        if key.split('_')[1] == call.data:
            markup.add(telebot.types.InlineKeyboardButton(text = key, callback_data = value))
    bot.send_message(call.message.chat.id, text='Домашнее задание на какой день вы хотите получить? ~(*^*)~', reply_markup = markup)
    
@bot.callback_query_handler(func=lambda call:call.data.startswith("day"))
def day(call):   
    for key, value in days_callback.items():
        if call.data == value:
            menu = telebot.types.InlineKeyboardMarkup()
            for i in range(len(days_subj[key])):
                menu.add(telebot.types.InlineKeyboardButton(text = days_subj[key][i][0], callback_data = days_subj[key][i][1]))
            bot.send_message(call.message.chat.id, text = f"Выбери предмет ({key}) o(^_-)o", reply_markup = menu)
        for i in range(len(days_subj[key])):
            if call.data in days_subj[key][i]:
                bot.send_message(call.message.chat.id, read(call.data))
                if read(call.data).split(":")[1] != " Задания нет":
                    bot.send_sticker(call.message.chat.id, sticker = stiker1)
                else:
                    bot.send_sticker(call.message.chat.id, sticker = stiker2)
                menu_spesh = telebot.types.InlineKeyboardMarkup()
                menu_spesh.add(telebot.types.InlineKeyboardButton(text = "Четная неделя", callback_data = "чет"))
                menu_spesh.add(telebot.types.InlineKeyboardButton(text = "Нечетная неделя", callback_data = "нечет"))
                bot.send_message(call.message.chat.id, text = "Изменить выбор (@_@???) ", reply_markup = menu_spesh)
  
bot.polling(none_stop = True)    