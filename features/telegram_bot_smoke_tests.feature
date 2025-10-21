Feature: Telegram Bot Smoke Tests
  As a student user
  I want to interact with the Telegram bot
  So that I can manage my study schedule

  @Smoke
  Scenario: User receives a welcome message on start command
    Given the Telegram bot API is available
    When the user sends "/start" command
    Then the bot should respond with message containing "Вітаю"

  @Smoke  
  Scenario: User sets study group successfully
    Given the Telegram bot API is available
    When the user sends "/setgroup КС-21" command
    Then the bot should respond with confirmation for group "КС-21"

  @Smoke
  Scenario: User requests today's schedule
    Given the Telegram bot API is available
    And the user has group "КС-21" set
    When the user sends "/today" command
    Then the bot should respond with schedule format
    And the response should not be an error

  @Parameterized
  Scenario Outline: User sets different study groups with parameters
    Given the Telegram bot API is available
    When the user sends "/setgroup <group>" command
    Then the bot should respond with confirmation for group "<group>"
    And the response should contain "<expected_text>"
    
    Examples:
      | group  | expected_text    |
      | КС-21  | КС-21            |
      | ІН-22  | ІН-22            |
      | ФІ-23  | ФІ-23            |
      | МТ-24  | МТ-24            |

  @Parameterized  
  Scenario Outline: User receives personalized welcome message
    Given the Telegram bot API is available
    And the user name is "<name>"
    When the user sends "/start" command
    Then the bot should respond with personalized welcome for "<name>"
    
    Examples:
      | name       |
      | Іван       |
      | Марія      |
      | Олексій    |
      | Наталія    |

  @DataTable
  Scenario: Bot handles multiple command variations
    Given the Telegram bot API is available
    When the user sends one of the following commands:
      | command         |
      | /start          |
      | /START          |
      | /Start          |
      | /start test     |
    Then the bot should respond with valid welcome message

  @DataTable
  Scenario: User tries different group inputs
    Given the Telegram bot API is available
    When the user tries to set group with different inputs:
      | input               | expected_result |
      | /setgroup КС-21     | success         |
      | /setgroup           | error           |
      | /setgroup VeryLongGroupName123 | error |
      | /setgroup AB-25     | success         |
    Then all group setting attempts should match expectations