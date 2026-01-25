from aiogram import F
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart, Command, or_f, StateFilter
from aiogram.types import Message, CallbackQuery

from ..routers import up_router
from ..up_states import MessageState
from utils import logger

from keyboard.InlineKeyboard import create_btns

logger.info("Profile прогрузился")

