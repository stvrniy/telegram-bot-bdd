Feature: Simple Smoke Tests
  As a student user
  I want to test basic bot functionality
  So that I can verify the BDD setup works

  @Simple
  Scenario: User receives welcome message
    Given the bot is ready for testing
    When the user sends "/start" command
    Then the bot should respond with welcome message

  @Simple  
  Scenario: User sets study group
    Given the bot is ready for testing
    When the user sends "/setgroup КС-21" command
    Then the bot should confirm group setup

  @Parameterized
  Scenario Outline: Parameterized group setting
    Given the bot is ready for testing
    When the user sends "/setgroup <group>" command
    Then the bot should confirm group "<group>"
    
    Examples:
      | group  |
      | КС-21  |
      | ІН-22  |