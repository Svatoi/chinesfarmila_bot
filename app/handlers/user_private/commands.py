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

async def back_to_menu(call: CallbackQuery, state: FSMContext):
   
    await state.set_state(MessageState.main_pg)

    await call.message.edit_text(text=(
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
    
    await message.edit_text(
        text=(
            "<b>💰 Магазин </b>\n\n"
            "Что именно вы хотите приобрести?"
        ),
        reply_markup=create_btns(btns={
            "🛒 Корзина": "backet_f",
            "⛏️ Фарм руды": "farm_ore_f",
            "🔧 Фарм компонентов": "farm_component_f",
            "⚙️ Фарм скрапа": "fram_skrap_f"
        }, size=(1, 1))
    )

@up_router.callback_query(F.data.startswith("shop_f"))
async def shop_command_call(call: CallbackQuery, state: FSMContext):

    await state.set_state(MessageState.shop_pg)
    
    await call.message.edit_text(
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
   

@up_router.callback_query(MessageState.main_pg , F.data.startswith("profile_f"))
async def profile_page(call: CallbackQuery, state: FSMContext):

    await state.set_state(MessageState.profile_pg)
    
    #Test 
    await call.message.edit_text(text=(
        "<b>👤 #user_name </b>\n\n"
        "📦 <b>Заказов всего:</b> 7  \n"
        "⏳ <b>Активных:</b> 1  \n\n"
        "💰 <b>Баланс:</b> 12.5$  \n"
        "🎁 <b>Бонусы:</b> 2.0$  \n\n"
        "⭐ <b>Репутация:</b> 4.6  \n"
        "🆔 <b>ID:</b> 83920145\n\n"
        "<i>Ниже ты можешь управлять заказами или вернуться в магазин</i> ⬇️"
    ),
        reply_markup=create_btns(btns={
            "🛒 Мои заказы": "my_orders_f",
            "➕ Пополнить баланс": "topup_balance_f",
            "⭐ Отзывы": "reviews_f",
            "⬅️ Назад в меню": "back"
    }, size=(1,2))
        )

@up_router.callback_query(F.data.startswith("back"))
async def back_command(call: CallbackQuery, state: FSMContext):
    current_state = await state.get_state()
    
    if current_state == MessageState.shop_pg:
        await back_to_menu(call, state)
    elif current_state == MessageState.profile_pg:
        await back_to_menu(call, state)
    elif current_state == MessageState.backet_pg:
        await shop_command_call(call, state)