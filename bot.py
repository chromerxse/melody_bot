import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

TOKEN = "8984361848:AAEx0SReWK6WkJ5wyIbbEnGokdqpFbSo_uM"
ADMIN_ID = 515887580

bot = Bot(token=TOKEN)
dp = Dispatcher()

players = {}
round_active = False
first_answer = None


@dp.message(CommandStart())
async def start(message: Message):

    if message.from_user.id == ADMIN_ID:
        keyboard = ReplyKeyboardMarkup(
            keyboard=[
                [KeyboardButton(text="▶️ НАЧАТЬ ПЕСНЮ")],
                [KeyboardButton(text="⏹ ЗАВЕРШИТЬ РАУНД")]
            ],
            resize_keyboard=True
        )

        await message.answer(
            "🎤 Панель ведущего",
            reply_markup=keyboard
        )
        return

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="Стол 1"), KeyboardButton(text="Стол 2")],
            [KeyboardButton(text="Стол 3"), KeyboardButton(text="Стол 4")],
            [KeyboardButton(text="Стол 5"), KeyboardButton(text="Стол 6")],
            [KeyboardButton(text="Стол 7"), KeyboardButton(text="Стол 8")],
            [KeyboardButton(text="Стол 9"), KeyboardButton(text="Стол 10")],
            [KeyboardButton(text="Стол 11"), KeyboardButton(text="Стол 12")],
            [KeyboardButton(text="Стол 13"), KeyboardButton(text="Стол 14")],
            [KeyboardButton(text="Стол 15")]
        ],
        resize_keyboard=True
    )

    await message.answer(
        "Выберите номер своего стола:",
        reply_markup=keyboard
    )


@dp.message(F.text.startswith("Стол"))
async def choose_table(message: Message):

    players[message.from_user.id] = message.text

    keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text="🎤 Я ЗНАЮ ПЕСНЮ!")]
        ],
        resize_keyboard=True
    )

    await message.answer(
        f"✅ Вы выбрали {message.text}",
        reply_markup=keyboard
    )


@dp.message(F.text == "▶️ НАЧАТЬ ПЕСНЮ")
async def start_round(message: Message):
    global round_active, first_answer

    if message.from_user.id != ADMIN_ID:
        return

    round_active = True
    first_answer = None

    await message.answer("🎵 Песня запущена. Ждём ответ!")


@dp.message(F.text == "⏹ ЗАВЕРШИТЬ РАУНД")
async def stop_round(message: Message):
    global round_active

    if message.from_user.id != ADMIN_ID:
        return

    round_active = False

    await message.answer("⏹ Раунд завершён")


@dp.message(F.text == "🎤 Я ЗНАЮ ПЕСНЮ!")
async def answer_button(message: Message):
    global round_active, first_answer

    if not round_active:
        await message.answer("⏳ Раунд ещё не начат")
        return

    table = players.get(message.from_user.id)

    if not table:
        await message.answer("Сначала выберите стол")
        return

    if first_answer is not None:
        await message.answer(
            f"🥇 Первым ответил: {first_answer}\n\n🎵 Ожидайте следующий раунд"
        )
        return

    first_answer = table
    round_active = False

    await message.answer(
        "🚨 Вы нажали первым!\n\n🎤 Сейчас называйте песню ведущему."
    )

    await bot.send_message(
        ADMIN_ID,
        f"🚨 ЕСТЬ ОТВЕТ!\n\n🥇 {table}\n\n🎤 Хочет назвать песню"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())