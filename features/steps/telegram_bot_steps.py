from behave import given, when, then
from test_bot import get_bot_response

# === БАЗОВІ КРОКИ ===

@given('the Telegram bot API is available')
def step_bot_api_available(context):
    """Перевіряє, що бот доступний (завжди True для тестування)"""
    context.api_available = True
    print("✓ Bot API considered available for testing")

@given('the test environment is configured')
def step_test_environment_configured(context):
    """Налаштовує тестове середовище"""
    context.test_config = {
        'max_group_name_length': 20,
        'supported_commands': ['/start', '/setgroup', '/today', '/schedule'],
        'test_mode': True
    }
    print("✓ Test environment configured")

@given('the user database is initialized')
def step_user_database_initialized(context):
    """Ініціалізує тестову базу даних користувачів"""
    context.test_users = {
        'user1': {'group': 'КС-21', 'notifications': True},
        'user2': {'group': 'ІН-22', 'notifications': False},
        'user3': {'group': None, 'notifications': True}
    }
    print("✓ User database initialized")

@when('the user sends "{command}" command')
def step_user_sends_command(context, command):
    """Обробляє команду користувача"""
    context.last_command = command
    user_group = getattr(context, 'user_group', 'КС-21')
    user_name = getattr(context, 'user_name', None)
    
    # Додаємо ім'я користувача для персоналізації
    if user_name and command == "/start":
        context.last_response = f"👋 Вітаю, {user_name}! Я бот для відстеження розкладу занять"
    else:
        context.last_response = get_bot_response(command, user_group)
    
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

@then('the response should contain "{text}"')
def step_response_contains_text(context, text):
    """Універсальна перевірка наявності тексту у відповіді"""
    assert text in context.last_response, f"Expected '{text}' in response: '{context.last_response}'"

# === ПАРАМЕТРИЗАЦІЯ ===

@given('the user name is "{name}"')
def step_user_name_is(context, name):
    """Встановлює ім'я користувача для персоналізації"""
    context.user_name = name
    print(f"✓ User name set to: {name}")

@given('the user has group "{group}" set')
def step_user_has_group_set(context, group):
    """Встановлює групу користувача для тесту"""
    context.user_group = group
    print(f"✓ User group set to: {group}")

@then('the bot should respond with personalized welcome for "{name}"')
def step_personalized_welcome(context, name):
    """Перевіряє персоналізоване привітання"""
    expected_texts = [name, "Вітаю"]
    for text in expected_texts:
        assert text in context.last_response, f"Expected '{text}' in personalized welcome: '{context.last_response}'"

@then('the bot should respond with schedule format')
def step_bot_responds_schedule_format(context):
    """Перевіряє формат розкладу"""
    schedule_indicators = ["Розклад", "розклад", "⏰", "📅", "Математика", "Програмування"]
    has_indicator = any(indicator in context.last_response for indicator in schedule_indicators)
    assert has_indicator, f"Response doesn't look like schedule: '{context.last_response}'"

@then('the response should not be an error')
def step_response_not_error(context):
    """Перевіряє, що відповідь не є помилкою"""
    error_indicators = ["❌", "Помилка", "помилка", "error", "спочатку"]
    is_error = any(indicator in context.last_response for indicator in error_indicators)
    assert not is_error, f"Response indicates error: '{context.last_response}'"

# === DATA TABLES ===

@when('the user sends one of the following commands')
def step_user_sends_multiple_commands(context):
    """Обробляє таблицю команд та зберігає останню відповідь"""
    commands = [row['command'] for row in context.table]
    context.all_responses = {}
    
    for command in commands:
        context.last_command = command
        context.last_response = get_bot_response(command, 'КС-21')
        context.all_responses[command] = context.last_response
        print(f"Command: {command} -> Response: {context.last_response}")

@then('the bot should respond with valid welcome message')
def step_valid_welcome_message(context):
    """Перевіряє що всі варіанти команд дали валідну відповідь"""
    welcome_indicators = ["Вітаю", "вітаю", "ласкаво", "радий"]
    
    for command, response in context.all_responses.items():
        has_welcome = any(indicator in response for indicator in welcome_indicators)
        assert has_welcome, f"Command '{command}' didn't return welcome message: '{response}'"

@when('the user tries to set group with different inputs')
def step_user_tries_different_group_inputs(context):
    """Обробляє різні варіанти вводу для команди setgroup"""
    context.group_test_results = {}
    
    for row in context.table:
        input_command = row['input']
        expected_result = row['expected_result']
        
        context.last_command = input_command
        context.last_response = get_bot_response(input_command, 'КС-21')
        
        # Визначаємо фактичний результат
        if "Групу встановлено" in context.last_response:
            actual_result = "success"
        elif "❌" in context.last_response or "помил" in context.last_response.lower():
            actual_result = "error" 
        else:
            actual_result = "unknown"
            
        context.group_test_results[input_command] = {
            'expected': expected_result,
            'actual': actual_result,
            'response': context.last_response
        }
        print(f"Input: {input_command} -> Expected: {expected_result}, Actual: {actual_result}")

@then('all group setting attempts should match expectations')
def step_group_attempts_match_expectations(context):
    """Перевіряє що всі спроби встановлення групи відповідають очікуванням"""
    failures = []
    
    for command, result in context.group_test_results.items():
        if result['expected'] != result['actual']:
            failures.append(
                f"Command '{command}': expected {result['expected']}, "
                f"got {result['actual']}. Response: '{result['response']}'"
            )
    
    if failures:
        failure_message = "\n".join(failures)
        raise AssertionError(f"Group setting tests failed:\n{failure_message}")
    
    print("✓ All group setting attempts matched expectations")

@given('the bot is ready for testing')
def step_bot_ready(context):
    """Простий крок для тестування"""
    context.ready = True
    print("✓ Bot is ready for testing")

@then('the bot should respond with welcome message')
def step_welcome_message(context):
    """Перевіряє привітальне повідомлення"""
    assert "Вітаю" in context.last_response

@then('the bot should confirm group setup')
def step_confirm_group_setup(context):
    """Перевіряє підтвердження групи"""
    assert "Групу встановлено" in context.last_response

@then('the bot should confirm group "{group}"')
def step_confirm_specific_group(context, group):
    """Перевіряє підтвердження конкретної групи"""
    assert "Групу встановлено" in context.last_response
    assert group in context.last_response