# import asyncio
# import logging
#
# from aiogram import Bot, Dispatcher,F
# from aiogram.filters import CommandStart,Command
# from aiogram.types import Message
# from pyexpat.errors import messages
#
# from config import TOKEN
#
# bot = Bot(token = TOKEN)
# dp = Dispatcher
#
# @dp.message(CommandStart())
# async def cmd_start(message:Message):             ##1
#     await message.ansewer('Assalomu aleykum !')
#     await message.reply(f"Assalomu aleykum.\n sizning telegram profilingiz ID raqami:{message.from_user.id}")
#
# @dp.message(Command('help'))
# async def get_help(message:Message):              ##2
#     await message.answer('Siz /help komandasini bosdingiz!')
#
# @dp.message(F.text == 'Na gap')
# async def how_are_you(message:Message):           ##3
#     await message.reply("Oydin !")
#
# @dp.message(F.text == 'Axvolingiz qalay')
# async def how_are_you(message:Message):           ##4
#     await message.reply("Yaxshi!Raxmat")
#
# @dp.message(F.text == "Nima gaplar ?")
# async def how_are_you(message:Message):           ##5
#     await message.reply("Hammasi joyida,o'zingizdachi ?")
#
# @dp.message(F.text == "Hammasi joyida !")
# async def how_are_you(message:Message):           ##6
#     await message.reply("Zo‘r! Keyingi rejalaring qanday?")
#
# @dp.message(F.text == "Sen nima maslahat berasan?")
# async def how_are_you(message:Message):           ##7
#     await message.reply("Sizga qo'limdan kelgancha maslahat beraman.Muommo nimada?")
#
# @dp.message(F.text == "Muommo yo'q! Kayfiyatingiz qalay")
# async def how_are_you(message:Message):           ##8
#     await message.reply("Yaxshi rahmat! O'zingdachi")
#
# @dp.message(F.text == 'oydin yuribsama')
# async def how_are_you(message:Message):               ##9
#     await message.reply("Yaxshi rahmat! O'zingna yaxshimisan")
#
# @dp.message(F.text == 'Bot bormi?')
# async def bot_available(message:Message):             ##10
#     await message.reply("Ha bor !")
#
# @dp.message(F.text == 'Rahmat')
# async def thank_you(message:Message):                 ##11
#     await message.reply("har doyim mamnunman sizga nima yordam kerak")
#
# @dp.message(F.text == "Qo'shiq eshtishni yaxshi ko'rasanmi")
# async def want_music(message:Message):                ##12
#     await message.reply("Men yoqtiraman.Sizchi")
#
# @dp.message(F.text == "Men kitob o'qimoqchi edim" )
# async def recomend_book(message:Message):             ##13
#     await message.reply("Men senga molxona asarni tavsiya beraman")
#
# @dp.message(F.text == 'Bugun ob-havo nichik?')
# async def weather_today(message: Message):            ##14
#     await message.reply("Bugun quyoshli va iliq havo bo'ladi!")
#
# @dp.message(F.text == 'Qayerdansiz?')
# async def where_are_you_from(message: Message):       ##15
#     await message.reply("Men botman  ! ")
#
# @dp.message(F.text == 'Qanday yordam bera olasiz manga?')
# async def offer_help(message: Message):               ##16
#     await message.reply("Sizga qanday yordam garak?")
# import logging
#
#
# @dp.message(F.text == 'Bugun nichik gun?')
# async def what_day(message: Message):                 ##17
#     await message.reply("Bugun zo'r gun!")
#
# @dp.message(F.text == "Bugun zo'r gunma?")
# async def good_day(message: Message):                 ##18
#     await message.reply("Hava zo'r gun !")
#
#
# @dp.message(F.text == 'Bo‘sh vaqtingizda novvi ish atasiz')
# async def free_time(message: Message):                    ##19
#     await message.reply("Siz bilan so'llashaman.")
#
# @dp.message(F.text == 'Manga pushti rang yaqadi!Sizachi')
# async def free_time(message: Message):                        ##20
#     await message.reply("Manga qara bilan oq yaqadi.")
#
# @dp.message(F.text == 'Futbolda qaysi qamanda yaqadi siza?')
# async def free_time(message: Message):                        ##21
#     await message.reply("Manga hamma qamanda yaqadi !Sangachi.")
#
# @dp.message(F.text == 'Manga real qamandasi yaqadi')
# async def free_time(message: Message):                           ##22
#     await message.reply("Dim zo'r qamanda 15 dona kubugi bor!")
#
# @dp.message(F.text == "Senga qanday musiqa yoqadi")
# async def what_music(message:Message):                            ##23
#     await message.reply("Menga hamma musiqa yoqadi")
#
# @dp.message(F.text == "Siz virtual olamdanmisiz")
# async def send_text(message:Message):                             ##24
#     await message.reply("Ha men virtual olamdanman")
#
#
#
#
# async def main():
#     await dp.start_polling(bot)
#
# if __name__ == 'main':
#     logging.basicConfig(level = logging.INFO)
#     try:
#         asyncio.run(main())
#     except KeyboardInterrupt:
#         print('\Goodbye')




