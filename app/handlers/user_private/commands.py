from aiogram import types, F
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart, Command, or_f, StateFilter
from aiogram.types import Message, URLInputFile

from .router import up_router
from utils import logger


@up_router.message(or_f(Command('start'), CommandStart(deep_link=True)))
async def start_command(message: Message):
    logger.info("Бот получил команду start")
    await message.answer_sticker(sticker="CAACAgIAAxkDAAMwaQZh8U_RhNhGKgi9cVXrKTjxX_sAAtqRAALejDhICjHHShlv7uQ2BA", emoji="👋")
    await message.answer(text=(
            "<b>👋 Хай!</b> Я вижу, что у тебя возникла проблема...\n\n"
            "<i>Мало ресурсов, тиммейт только сливает, а если ты соло игрок то клан не дает спокойно жить?</i>\n\n"
            "Не переживай <b>мы уже решили эту проблему</b> ✅\n\n"
            "🔥 У нас ты найдёшь самых лучших и доступных фармил!\n"
            "Даже китайские фармилы нервно отдыхают в сторонке 😎\n\n"
            "<b>Вот команды бота:</b>\n\n"
            "➡️ <code>/help</code> - помогает сориентироваться в боте\n"
            "➡️ <code>/profile</code> - твой профиль, история заказов и статус текущих работ"
    ))