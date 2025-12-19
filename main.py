from aiogram import Bot,Dispatcher,types,F
import asyncio

from aiogram.types import ContentType

bot=Bot(token="8319376099:AAGnTwE6RYFTkElejaDB8Gi9NSI6udoAkVs")
dp=Dispatcher()

# 1-vazifa

# user_id="Sardor"

# @dp.message(F.text==user_id)
# async def e(message: types.Message):
#         await message.answer("Sizning do'stingiz user_id")

# @dp.message(F.text!=user_id)
# async def e(message: types.Message):
#         await message.answer("Siz ro'yxatdan o'tmagansiz")

# 2-vazifa

@dp.message(F.text)
async def echo(message: types.Message):
    await message.reply("Siz text yubordingiz!")
@dp.message(F.audio)
async def echo(message: types.Message):
    await message.reply("Siz audio yubordingiz!")        # --> Bu kodda foydalanuvchi telegram botdagi foydalanuvchi nazarda tutilgan, ya'ni telegram botda qandaydir bir odam narsa kiritadi va telgram bot unga javob beradi
@dp.message(F.location)
async def echo(message: types.Message):
    await message.reply("Siz lokatsiya yubordingiz!")

async def main():
    print("Bot is start...")
    await dp.start_polling(bot)

if __name__=="__main__":
    asyncio.run(main())