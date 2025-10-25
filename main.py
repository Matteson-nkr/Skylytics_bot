import telebot
import requests
import json


bot = telebot.TeleBot("8029750519:AAEO9nSxQrwlZSpyGOBP-96qx0TlVQ2pYigpython")

Api = 'a4bc369dcbc75c8fa196bddfd964b0ab'

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(message.chat.id,"🌦️ Где сегодня проверим погоду — Париж, Москва или, может, твой любимый город? ☺️")

@bot.message_handler(content_types=['text'])
def get_weather(message):
    city = message.text.strip().capitalize()
    res = requests.get(f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid={Api}&units=metric')
    if res.status_code == 200:
        data = json.loads(res.text)
        bot.reply_to(message,f'🌦 Погода в {city} прямо сейчас — вот что показывает небо:: {data["main"]["temp"]} ')
        temp = data['main']['temp']
        image  = (
            ("C32E1D65-C3A1-4056-8EAE-A7CC9DEC3095.jpeg" )
            if temp < 0 else
            ("B2D438C4-3E40-4228-A9E8-351680F00751.jpeg")
            if temp < 10 else
            ("9304EBA7-682F-4A73-9E9A-8859119F266C.jpeg" )
            if temp < 30 else
            ("017067DE-4631-4039-A438-CF027D405F7F_4_5005_c.jpeg")
        )
        file = open('./' + image , 'rb')
        bot.send_photo(message.chat.id, file)
    else:
        bot.reply_to(message, '''🌧️ Хм... Я не смог найти такой город 😕
Попробуй ещё раз, например: Москва, Париж или Ереван.
(Проверь, что название написано без ошибок 🌍''')




bot.polling(none_stop=True)