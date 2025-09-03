elif call.data.startswith("minus_"):
with open("data.json", 'r', encoding="utf-8") as file:
    data = json.load(file)
text, item = call.data.split("_")
name, count = item.split(",")
for client_id in data["clients"]:
    print(client_id, call.message.chat.id)
    if client_id['id'] == str(call.message.chat.id):
        client = client_id
for food in client["cart"]:
    print("amogus")
    if food[0] == str(name):
        print("abobus")
        print(food, name)
        food[1] = int(food[1]) - 1
        if food[1] <= 0: