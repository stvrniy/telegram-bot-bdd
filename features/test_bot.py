"""Тестовий модуль для імітації відповідей бота з підтримкою параметризації"""

def get_bot_response(command, user_group=None):
    """Імітує відповіді бота на команди з підтримкою параметризації"""
    
    # Базові відповіді
    responses = {
        "/start": "👋 Вітаю! Я бот для відстеження розкладу занять",
        "/today": f"📅 Розклад на сьогодні для {user_group or 'КС-21'}:\n⏰ 10:00: Математика (ауд. 301)\n⏰ 12:00: Програмування (ауд. 205)",
        "/schedule": f"📋 Повний розклад для {user_group or 'КС-21'}:\nПонеділок: Математика 10:00\nВівторок: Програмування 12:00"
    }
    
    # Обробка команди setgroup з параметризацією
    if command.startswith("/setgroup"):
        parts = command.split(" ")
        if len(parts) >= 2 and parts[1]:
            group_name = parts[1]
            # Валідація довжини назви групи
            if len(group_name) <= 20:
                return f"✅ Групу встановлено: {group_name}"
            else:
                return "❌ Назва групи занадто довга! Максимум 20 символів"
        else:
            return "❌ Будь ласка, вкажіть назву групи!"
    
    # Обробка варіантів команди start
    if command.lower().startswith("/start"):
        return "👋 Вітаю! Я бот для відстеження розкладу занять"
    
    return responses.get(command, "❌ Невідома команда")