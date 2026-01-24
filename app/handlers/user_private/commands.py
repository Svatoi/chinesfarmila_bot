from aiogram import F
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart, Command, or_f, StateFilter
from aiogram.types import Message, CallbackQuery

from ..routers import up_router
from ..up_states import MessageState
from utils import logger

from .shop import *

from keyboard.InlineKeyboard import create_btns

logger.info("Хендлер по командам загружился")

@up_router.message(or_f(Command('start'), CommandStart(deep_link=True)))
async def start_command(message: Message, state: FSMContext):
    
    await state.clear()
    
    await state.set_state(MessageState.main_pg)
    
    await message.answer_sticker(sticker="CAACAgIAAxkDAAMwaQZh8U_RhNhGKgi9cVXrKTjxX_sAAtqRAALejDhICjHHShlv7uQ2BA", emoji="👋")
    await message.answer(text=(
            "<b>👋 Хай!</b> Я вижу, что у тебя возникла проблема...\n\n"
            "<i>Мало ресурсов, тиммейт только сливает, а если ты соло игрок то клан не дает спокойно жить?</i>\n\n"
            "Не переживай <b>мы уже решили эту проблему</b> ✅\n\n"
            "🔥 У нас ты найдёшь самых лучших и доступных фармил!\n"
            "Даже китайские фармилы нервно отдыхают в сторонке 😎\n\n"
            "<b>Ниже ты можешь перейти в магазин или в свой профиль</b>"
    ), reply_markup=create_btns(btns={
            "👤 Профиль": "profile_f",
            "💎 Магазин": "shop_f"
    }, size=(1,2)))
    
@up_router.message(Command('shop'))
async def shop_command(message: Message, state: FSMContext):
    
    await state.clear()
    
    await state.set_state(MessageState.shop_pg)
    
    await message.answer(
        text=(
            "<b>💰 Магазин </b>\n\n"
            "Что именно вы хотите приобрести?"
        ),
        reply_markup=create_btns(btns={
            "🛒 Корзина": "backet_f",
            "⛏️ Фарм руды": "farm_ore_f",
            "🔧 Фарм компонентов": "farm_component_f",
            "⚙️ Фарм скрапа": "fram_skrap_f",
            "⬅️ Назад": "back"
        }, size=(1, 1))
    )

@up_router.callback_query(F.data.startswith("shop_f"))
async def shop_command_call(call: CallbackQuery, state: FSMContext):
    
    await state.set_state(MessageState.shop_pg)
    
    await call.message.answer(
         text=(
            "<b>💰 Магазин </b>\n\n"
            "Что именно вы хотите приобрести?"
        ),
        reply_markup=create_btns(btns={
            "🛒 Корзина": "backet_f",
            "⛏️ Фарм руды": "farm_ore_f",
            "🔧 Фарм компонентов": "farm_component_f",
            "⚙️ Фарм скрапа": "farm_skrap_f",
            "⬅️ Назад": "back"
        }, size=(1, 1))
    )
   

@up_router.callback_query(F.data.startswith("profile_f"))
async def help_command(call: CallbackQuery, state: FSMContext):
    
    await state.set_state(MessageState.profile_pg)
    
    await call.message.edit_text(
        text=(
            "<b>👤 Ваш профиль</b>\n\n"
            "🎁 <b>Бонусы:</b> будут отображаться здесь\n"
            "💵 <b>Общая сумма покупок:</b> ...\n"
            "🛒 <b>Товаров в корзине:</b> ...\n"
            "🌍 <b>Сервер:</b> ...\n"
        ),
        reply_markup=create_btns(btns={
            "📦 Мои заказы": "orders_f",
            "🌐 Сменить сервер": "server_f",
            "📜 История покупок": "history_f",
            "⬅️ Назад": "back"
        })
    )
    await state.set_state(MessageState.profile_pg)


@up_router.callback_query(F.data.startswith("back"))
async def back_command(call: CallbackQuery, state: FSMContext):
    current_state = await state.get_state()
    
    if current_state == MessageState.backet_pg:
        await shop_command_call(call, state)