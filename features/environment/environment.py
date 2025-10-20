def before_all(context):
    """Виконується перед усіма тестами"""
    print("=== Setting up test environment ===")
    context.config.setup_logging()

def before_scenario(context, scenario):
    """Виконується перед кожним сценарієм"""
    print(f"\n=== Starting scenario: {scenario.name} ===")
    # Ініціалізація тестових даних
    context.test_data = {}

def after_scenario(context, scenario):
    """Виконується після кожного сценарієму"""
    print(f"=== Finished scenario: {scenario.name} ===")
    # Очищення тестових даних
    context.test_data = {}