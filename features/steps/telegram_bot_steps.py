import requests
from behave import given, when, then
import json
import os
import sys
import asyncio

# Додаємо шлях до модулів проекту
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))

# Імпортуємо функції з вашого бота
from handlers.student_commands import get_start_response, get_setgroup_response, get_today_response

@given('the Telegram bot API is available')
def step_bot_api_available(context):
    """Перевіряє, що бот доступний (завжди True для тестування)"""
    context.api_available = True
    # Для тестування вважаємо, що API завжди доступне
    print("✓ Bot API considered available for testing")

@when('the user sends "{command}" command')
def step_user_sends_command(context, command):
    """Обробляє команду користувача"""
    context.last_command = command
    
    # Викликаємо відповідні функції бота
    if command == "/start":
        context.last_response = get_start_response()
    elif command.startswith("/setgroup"):
        group = command.split(" ")[1] if " " in command else ""
        context.last_response = get_setgroup_response(group)
    elif command == "/today":
        # Для /today потрібна група користувача
        user_group = getattr(context, 'user_group', 'КС-21')
        context.last_response = get_today_response(user_group)
    else:
        context.last_response = "❌ Невідома команда"
    
    print(f"Command: {command} -> Response: {context.last_response}")

@then('the bot should respond with message containing "{text}"')
def step_bot_responds_with_text(context, text):
    """Перевіряє, що відповідь бота містить очікуваний текст"""
    assert text in context.last_response, f"Expected '{text}' in response: '{context.last_response}'"

@then('the bot should respond with confirmation for group "{group}"')
def step_bot_confirms_group(context, group):
    """Перевіряє підтвердження встановлення групи"""
    expected_texts = ["Групу встановлено", group]
    for text in expected_texts:
        assert text in context.last_response, f"Expected '{text}' in response: '{context.last_response}'"

@given('the user has group "{group}" set')
def step_user_has_group_set(context, group):
    """Встановлює групу користувача для тесту"""
    context.user_group = group
    print(f"✓ User group set to: {group}")

@then('the bot should respond with schedule format')
def step_bot_responds_schedule_format(context):
    """Перевіряє формат розкладу"""
    schedule_indicators = ["Розклад", "розклад", "⏰", "📅", "Математика"]
    has_indicator = any(indicator in context.last_response for indicator in schedule_indicators)
    assert has_indicator, f"Response doesn't look like schedule: {context.last_response}"

@then('the response should not be an error')
def step_response_not_error(context):
    """Перевіряє, що відповідь не є помилкою"""
    error_indicators = ["❌", "Помилка", "помилка", "error", "спочатку"]
    is_error = any(indicator in context.last_response for indicator in error_indicators)
    assert not is_error, f"Response indicates error: {context.last_response}"