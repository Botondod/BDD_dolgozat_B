from behave import given, when, then
from src.number_rounding import round_number


@given('number is "{number:g}"')
def step_given_number(context, number):
    context.number = float(number)

@given('decimals number are "{decimals:g}"')
def step_given_decimals(context, decimals):
    context.decimals = int(decimals)

@when('I round the number')
def step_when_i_round_the_number(context):
    context.actual_answer = round_number(context.number, context.decimals)

@then('I should be told "{expected_answer:g}"')
def step_then_i_should_be_told(context, expected_answer):
    assert context.actual_answer == expected_answer, \
    f"Expected '{expected_answer}', but got '{context.actual_answer}'"