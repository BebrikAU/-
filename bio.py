#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import asyncio
import os
from typing import Final

from apscheduler.schedulers.asyncio import AsyncIOScheduler
import pytz
from aiogram import Bot, Dispatcher, F
from aiogram.types import (CallbackQuery, InlineKeyboardButton,
                           InlineKeyboardMarkup)
from aiogram.utils.keyboard import InlineKeyboardBuilder

class ChannelManager:
    
    
    def __init__(self):
        self._initialize_environment()
        self.bot = Bot(token=self._get_bot_token())
        self.dispatcher = Dispatcher()
        self._setup_handlers()
        
    def _initialize_environment(self):
        os.environ['TZ'] = 'Europe/Moscow' #Временная зона
        try:
            import time
            time.tzset()
        except AttributeError:
            pass
    
    def _get_bot_token(self) -> str:
        return 'ВАШ ТОКЕН'
    
    def _setup_handlers(self):
        self.dispatcher.callback_query.register(
            self._handle_scam_button,
            F.data == 'scam_button'
        )
    
    async def _prepare_keyboard_layout(self) -> InlineKeyboardMarkup:
        builder = InlineKeyboardBuilder()
        #Кнопки и ряды
        builder.row(
            self._create_button("Steam", "https://steamcommunity.com/id/iddexxme/"),
            self._create_button("GitHub", "https://github.com/BebrikAU"),
            self._create_button("Roblox", "https://www.roblox.com/users/856764147/profile")
        )
        
        # Второй ряд кнопок
        builder.row(
            self._create_button("FunPay", "https://funpay.com/users/5088766/"),
            self._create_button("MyShop", "https://t.me/cleveloper"),
            self._create_button("ТГК", "https://t.me/housebyiddexx")
        )
        
        # Отдельная кнопка
        builder.row(self._create_button("Фри робуксы", callback_data="scam_button"))
        
        return builder.as_markup()
    
    def _create_button(self, text: str, url: str = None, callback_data: str = None) -> InlineKeyboardButton:

        if url:
            return InlineKeyboardButton(text=text, url=url)
        return InlineKeyboardButton(text=text, callback_data=callback_data)
    
    async def publish_channel_message(self):
        CHANNEL_ID: Final = -1002821926724 #Айди вашего канала
        
        message_content = """
Всем q
Этот тгк создан для тех, кто заинтересовался мной. Здесь я указал информацию, которую готов открыть для общего доступа. 
Если вас интересует что-то большее, пожалуйста, обратитесь ко мне в личные сообщения.
Желаю всем удачи и душевного спокойствия.
(@iddexxowner/@cIeveloper)

Имя: Ярослав
Возраст: 15
**Важное**: Не занимаюсь нелегальной деятельностью.
        """
        
        try:
            await self.bot.send_message(
                chat_id=CHANNEL_ID,
                text=message_content,
                reply_markup=await self._prepare_keyboard_layout()
            )
        except Exception as e:
            print(f"Ошибка публикации: {e}")
    
    async def _handle_scam_button(self, callback: CallbackQuery):
        """Обработчик нажатия на кнопку"""
        await callback.answer()
        await callback.message.edit_text(text="Некорректный запрос")
    
    async def run_scheduler(self):
        """Запуск планировщика задач"""
        scheduler = AsyncIOScheduler(timezone=pytz.timezone('Europe/Moscow'))
        scheduler.add_job(
            self.publish_channel_message,
            'interval',
            seconds=10  # Можете выставить время в секундах до создания нового био
        )
        scheduler.start()
    
    async def start(self):
        """Основной цикл работы бота"""
        await self.run_scheduler()
        await self.dispatcher.start_polling(self.bot)

if __name__ == '__main__':
    manager = ChannelManager()
    asyncio.run(manager.start())