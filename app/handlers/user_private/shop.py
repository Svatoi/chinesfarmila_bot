from aiogram import F
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart, Command, or_f, StateFilter
from aiogram.types import Message, CallbackQuery

from ..routers import up_router
from ..up_states import MessageState
from utils import logger

from keyboard.InlineKeyboard import create_btns

logger.info("Shop прогрузился")

            # "🛒 Корзина": "backet_f",
            # "⛏️ Фарм руды": "farm_ore_f",
            # "🔧 Фарм компонентов": "farm_component_f",
            # "⚙️ Фарм скрапа": "fram_skrap_f",
            # "⬅️ Назад": "back

@up_router.callback_query(MessageState.shop_pg , F.data.startswith("backet_f"))
async def backet_page(call: CallbackQuery, state: FSMContext):
    
    await state.set_state(MessageState.backet_pg)
    
    await call.message.answer("Корзина пуста")
    
@up_router.callback_query(MessageState.shop_pg , F.data.startswith("farm_ore_f"))
async def backet_page(call: CallbackQuery, state: FSMContext):
    
    await state.set_state(MessageState.farm_ore_pg)
    
    await call.message.answer("Test")
    
    
@up_router.callback_query(MessageState.shop_pg , F.data.startswith("farm_component_f"))
async def backet_page(call: CallbackQuery, state: FSMContext):
    
    await state.set_state(MessageState.farm_component_pg)
    
    await call.message.answer("Test")
    
    
@up_router.callback_query(MessageState.shop_pg , F.data.startswith("farm_skrap_f"))
async def backet_page(call: CallbackQuery, state: FSMContext):
    
    await state.set_state(MessageState.farm_skrap_pg)
    
    await call.message.answer("Test")