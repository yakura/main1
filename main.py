from aiogram import Bot, Dispatcher, types, executor
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
import requests
from deep_translator import GoogleTranslator

city = "Moscow,RU"
appid = "cd71767af66b12709923a32dfa9aae35"
token = '8268655179:AAGe9Th0-d9tHKTp94TvfgYqOMHIPCp639s'

bot = Bot(token=token)
dp = Dispatcher(bot)

keyboard_1 = ReplyKeyboardMarkup(resize_keyboard=True)
button_1 = KeyboardButton('Шутка')
button_2 = KeyboardButton('Фото')
button_3 = KeyboardButton('Погода на сегодня')
button_4 = KeyboardButton('Аниме')
button_5 = KeyboardButton('Погода на следующую неделю')
keyboard_1.add(button_1, button_2, button_3, button_4, button_5)

@dp.message_handler(commands='start')
async def start(message: types.Message):
    await message.answer('Привет', reply_markup=keyboard_1)

@dp.message_handler(lambda message: message.text == 'Шутка')
async def button_1(message: types.Message):
    res = requests.get("https://geek-jokes.sameerkumar.website/api?format=json")
    data = res.json()
    await message.answer(GoogleTranslator(source='auto', target='ru').translate(data["joke"]))

@dp.message_handler(lambda message: message.text == 'Фото')
async def button_2(message: types.Message):
    await message.answer_photo(photo='https://pic.rutubelist.ru/video/2025-01-09/59/6f/596fbf98056e248f7ad0517b885b2957.jpg', caption='Фотка')

@dp.message_handler(lambda message: message.text == 'Погода на сегодня')
async def button_3(message: types.Message):
    res = requests.get("http://api.openweathermap.org/data/2.5/weather", params={'q': city, 'units': 'metric', 'lang': 'ru', 'APPID': appid})
    data = res.json()
    await message.answer("Погодные условия: " + str(data['weather'][0]['description']) + "\nТемпература: " + str(data['main']['temp']) + "\nМинимальная температура: " + str(data['main']['temp_min']) + "\nМаксимальная температура: " + str(data['main']['temp_max']) + '\nСкорость ветра: ' + str(data['wind']["speed"]) + '\nВидимость: ' + str(data["visibility"]) + '\nОблачность: ' + str(data["clouds"]["all"]))

@dp.message_handler(lambda message: message.text == 'Погода на следующую неделю')
async def button_5(message: types.Message):
    res = requests.get("http://api.openweathermap.org/data/2.5/forecast", params={'q': city, 'units': 'metric', 'lang': 'ru', 'APPID': appid})
    data = res.json()
    for i in data['list']:
        await message.answer("Дата: " + str(i['dt_txt']) + "\nТемпература: " + str('{0:+3.0f}'.format(i['main']['temp'])) + "\nПогодные условия: " + str(i['weather'][0]['description']) + "\nСкорость ветра: " + str(i['wind']["speed"]) + "\nВидимость: " + str(i["visibility"]) + " \nОблачность: " + str(i["clouds"]["all"]))

@dp.message_handler(lambda message: message.text == 'Аниме')
async def button_4(message: types.Message):
    res = requests.get("https://kitsu.io/api/edge/anime?filter[text]=dead")
    data = res.json()
    for i in data["data"]:
        await message.answer('ID - ' + str(i["id"]) + '\nСсылка - ' + str(i['attributes']['posterImage']['large']) + '\nНазвание - ' + str(GoogleTranslator(source='auto', target='ru').translate(i['attributes']['slug'])) + '\nОписание - '+ str(GoogleTranslator(source='auto', target='ru').translate(i['attributes']['synopsis'])))

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates= True)