from aiogram.fsm.state import State, StatesGroup


class RegistrationStates(StatesGroup):
    waiting_lang = State()
    waiting_name = State()
    waiting_phone = State()
    waiting_region = State()
    waiting_channels = State()
