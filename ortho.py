import telebot
from telebot import types

bot = telebot.TeleBot("8462444168:AAElVlEU-Lr3vmU7hglHUjknicMyxiHS24I")

def main_menu():
    markup = types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        types.InlineKeyboardButton("Наш сайт 🌐", url="https://orthoclinic.ua/"),
        types.InlineKeyboardButton("Instagram", url="https://www.instagram.com/orthoclinic_dnepr?igsh=cnI3djN3bTYxbWJ3")
    )
    markup.add(types.InlineKeyboardButton("FAQ❓", callback_data="faq"))
    return markup

def back_to_menu():
    markup = types.InlineKeyboardMarkup()
    markup.add(types.InlineKeyboardButton("↩️ Головне меню", callback_data="menu"))
    return markup
def load_faq():
    with open("info.txt", "r", encoding="utf-8") as f:
        return f.read()

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(
        message.chat.id,
        "👋 Вітаємо в OrthoClinic!\nБудь-ласка, оберіть потрібну дію нижче ☺️",
        reply_markup=main_menu()
    )

@bot.callback_query_handler(func=lambda call: call.data == "faq")
def faq(call):
    bot.send_message(call.message.chat.id, load_faq())
    bot.send_message(call.message.chat.id, "Повернутися до головного меню:", reply_markup=back_to_menu())

@bot.callback_query_handler(func=lambda call: call.data == "menu")
def menu(call):
    bot.send_message(
        call.message.chat.id,
        "🦷Головне меню",
        reply_markup=main_menu()
    )


bot.infinity_polling()
