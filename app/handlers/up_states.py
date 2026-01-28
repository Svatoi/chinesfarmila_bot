from aiogram.fsm.state import StatesGroup, State

class MessageState(StatesGroup):
    
    main_pg = State()
    shop_pg = State()
    profile_pg = State()
    
    selecting_state = State()
    
    # Shop
    backet_pg = State()
    farm_ore_pg = State()
    farm_component_pg = State()
    farm_skrap_pg = State()
    
    # Profile
    orders_pg = State()
    topup_balance_pg = State()
    reviews_pg = State()
