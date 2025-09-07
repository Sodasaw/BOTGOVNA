import calendar
import json
print("abobus")

import telebot
from telebot import types

TOKEN = "7858410459:AAH-_jc2OtrJE5HLfecAuauH5PzECiSv6Dg"
ITEM_PER_PAGE = 3
bot = telebot.TeleBot(TOKEN)
with open("data.json", "r", encoding="utf-8") as file:
    data = json.load(file)
user_info = {}
menu_items = [
        {"name": "Грибной суп", "price": "450 руб.", "photo": "mushroom_soup.png"},
        {"name": "Салат Цезарь", "price": "550 руб.", "photo": "caesar.png"},
        {"name": "Утка с апельсинами", "price": "700 руб.", "photo": "duck_orange.png"},
        {"name": "Бефстроганов", "price": "650 руб.", "photo": "stroganoff.png"},
        {"name": "Ризотто", "price": "500 руб.", "photo": "risotto.png"},
        {"name": "Тирамису", "price": "400 руб.", "photo": "tiramisu.png"},
        {"name": "Блины", "price": "300 руб.", "photo": "pancakes.png"},
        {"name": "Паста Карбонара", "price": "550 руб.", "photo": "carbonara.png"},
        {"name": "Гаспачо", "price": "350 руб.", "photo": "gazpacho.png"},
        {"name": "Фалафель", "price": "400 руб.", "photo": "falafel.png"}

]
@bot.message_handler(commands=['start'])
def handle_start(message):
    bot.send_message(message.chat.id, "Здравствуйте, это бот компании МППГ(Мы Продаём Полное Говно). Чяго желаете?", reply_markup=button_menu())
@bot.message_handler(commands=['add_info'])
def add_info(message):
    bot.send_message(message.chat.id, "Введите имя")
    bot.register_next_step_handler(message, your_name)

def create_order(message):
    bot.send_message(message.chat.id, text="Вашь заказ принят")
    bot.send_message(message.chat.id, text="(Это тестовый бот и прихода товара не будет)")

def button_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=False)
    btn1 = types.KeyboardButton("Выбор Приборов")
    btn2 = types.KeyboardButton("Корзина")
    btn3 = types.KeyboardButton("Заказать")
    btn4 = types.KeyboardButton("Записать меня")

    markup.add(btn1, btn2, btn3, btn4)
    return markup
@bot.message_handler(func=lambda message: True)
def echo_all(message):
    if message.text == "Записать меня":
        with open('data.json', 'r', encoding='utf-8') as file:
            data = json.load(file)
        # for client in data["clients"]:
        #     if client['id'] != str(message.chat.id):
        if str(message.chat.id) not in data["clients"]:
            client_id = str(message.chat.id)
            print(str(message.chat.id))
            really = True
            if really == True:
                new_client = {"id": client_id, "name": "None", "phone": "None", "cart": []}
                data["clients"].append(new_client)
                print("я крутой")
                bot.send_message(message.chat.id, text="Вы записаны")

        with open('data.json', 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False)
    if message.text == "Выбор Приборов":
        bot.send_message(message.chat.id, "Выбирайте вещи на ваш выбор.", reply_markup=generate_menu_keyboard())
    elif message.text == "Корзина":
        items_in_cart = get_cart(message.chat.id)

        markup = types.InlineKeyboardMarkup()

        for item in items_in_cart:


            minus_button = types.InlineKeyboardButton("-", callback_data=f"minus_{item[0]},{item[1]}")
            name_button = types.InlineKeyboardButton(f"{item[0]} x{item[1]}", callback_data=f"name_{item}")
            plus_button = types.InlineKeyboardButton("+", callback_data=f"plus_{item[0]}, {item[1]}")
            print(item)

            # Добавляем кнопки в строку markup
            markup.add(minus_button, name_button, plus_button)

        bot.send_message(message.chat.id, "Корзина:", reply_markup=markup)
    elif message.text == "Заказать":
        items_in_cart = get_cart(message.chat.id)
        bot.send_message(message.chat.id, f"Ваш заказ:")
        for item in items_in_cart:
            bot.send_message(message.chat.id, f"{item[0]} x{item[1]}")

        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        btn4 = types.KeyboardButton("Подтвердить")
        btn5 = types.KeyboardButton("Отменить")
        markup.add(btn4,btn5)
        bot.send_message(message.chat.id, "Подвердите ваш заказ", reply_markup=markup)
    elif message.text == "Отменить":
        markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
        btn1 = types.KeyboardButton("Выбор Приборов")
        btn2 = types.KeyboardButton("Корзина")
        btn3 = types.KeyboardButton("Заказать")
        markup.add( btn1,btn2,btn3)
        bot.send_message(message.chat.id, text="Заказ не принят. Вы можете изменить его", reply_markup=markup)
    elif message.text == "Подтвердить":
        bot.send_message(message.chat.id, text="Введите ваш адрес"
                                               "(Примечание: если такого адреса не существует или доставка туда не возможна, заказ будет отменён")
        bot.register_next_step_handler_by_chat_id(message.chat.id, callback=create_order)





def your_name(message):
    name = message.text
    bot.send_message(message.chat.id, "Введите номер телефона")
    bot.register_next_step_handler(message, your_number)


def your_number(message):
    number = message.text

def generate_basket_keyboard(message):
    keyboard = types.InlineKeyboardMarkup()
    cart = get_cart(message.chat.id)
    for food in cart:
        button = types.InlineKeyboardButton(food, callback_data=f"food_{food}")
        keyboard.add(button)
    return keyboard
def generate_menu_keyboard(page=0):
    keyboard = types.InlineKeyboardMarkup()
    start_index = page * ITEM_PER_PAGE
    end_index = start_index + ITEM_PER_PAGE

    if end_index < len(menu_items):
        keyboard.add(types.InlineKeyboardButton(text=">>", callback_data=f"page_{page + 1}"))
    for menu_item in menu_items[start_index:end_index]:
        button = types.InlineKeyboardButton(menu_item["name"], callback_data=f"item_{menu_items.index(menu_item)}")
        keyboard.add(button)
    if page > 0:
        keyboard.add(types.InlineKeyboardButton(text="<<", callback_data=f"page_{page-1}"))

    return keyboard
@bot.callback_query_handler(func=lambda call: True)
def query_handler(call):
    if call.data.startswith("page_"):
        text, page = call.data.split("_")
        keyboard = generate_menu_keyboard(int(page))
        bot.edit_message_text(chat_id=call.message.chat.id, message_id=call.message.message_id, text="Товары", reply_markup=keyboard)
    elif call.data.startswith("item_"):

        text, item_index = call.data.split("_")

        bot.send_message(call.message.chat.id, f"{menu_items[int(item_index)]['name']} добавлено в заказ")
        add_to_cart(call.message.chat.id,menu_items[int(item_index)]["name"])
    elif call.data.startswith("minus_"):
        with open("data.json", 'r', encoding="utf-8") as file:
            data = json.load(file)
        text, item = call.data.split("_")
        name, count = item.split(",")
        client_found = False
        for client in data["clients"]:
            if client['id'] == str(call.message.chat.id):
                client_found = True
                # Ищем товар в корзине
                for i, food in enumerate(client["cart"]):
                    if food[0] == name:
                        food[1] = int(food[1]) - 1
                        if food[1] <= 0:
                            # Удаляем товар из корзины
                            client["cart"].pop(i)
                        break
                break


        with open("data.json", 'w', encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False)

    elif call.data.startswith("plus_"):
        with open("data.json", 'r', encoding="utf-8") as file:
            data = json.load(file)
        text, item = call.data.split("_")
        name, count = item.split(",")
        client_found = False
        for client in data["clients"]:
            if client['id'] == str(call.message.chat.id):
                client_found = True
                # Ищем товар в корзине
                for i, food in enumerate(client["cart"]):
                    if food[0] == name:
                        food[1] = int(food[1]) + 1
                        if food[1] <= 0:
                            # Удаляем товар из корзины
                            client["cart"].pop(i)
                        break
                break


        with open("data.json", 'w', encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False)
    








def get_cart(client_id):


    with open("data.json", 'r', encoding="utf-8") as file:
        data = json.load(file)


    clients = data.get("clients", [])
    for client in clients:
        if client.get("id") == str(client_id):
            return client.get("cart", [])

    return None
# get_cart(000000)
def add_to_cart(client_id, item):
    with open("data.json", 'r', encoding="utf-8") as file:
        data = json.load(file)

    clients = data.get("clients", [])
    for client in clients:
        if client.get("id") == str(client_id):
            for cart_item in client["cart"]:
                print(12, cart_item[0], item)
                print(cart_item)
                if cart_item[0] == item:

                    cart_item[1] += 1
                    break
            else:
                client["cart"].append([item, 1])

    with open("data.json", 'w', encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False)





bot.polling()