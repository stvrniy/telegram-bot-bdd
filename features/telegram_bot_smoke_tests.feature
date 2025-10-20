Feature: Telegram Bot Smoke Tests
  As a student user
  I want to interact with the Telegram bot
  So that I can manage my study schedule

  Background:
    Given the Telegram bot API is available

  @Smoke
  Scenario: User receives a welcome message on start command
    When the user sends "/start" command
    Then the bot should respond with message containing "Вітаю"

  @Smoke  
  Scenario: User sets study group successfully
    When the user sends "/setgroup КС-21" command
    Then the bot should respond with confirmation for group "КС-21"

  @Smoke
  Scenario: User requests today's schedule
    Given the user has group "КС-21" set
    When the user sends "/today" command
    Then the bot should respond with schedule format
    And the response should not be an error