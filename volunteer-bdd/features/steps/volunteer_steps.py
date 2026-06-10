from behave import given, when, then

@given("a volunteer is logged in")
def step_volunteer_logged_in(context):
    context.logged_in = True

@given("an opportunity has open volunteer slots")
def step_opportunity_has_slots(context):
    context.open_slots = 3

@given("an opportunity has no open volunteer slots")
def step_opportunity_has_no_slots(context):
    context.open_slots = 0

@when("the volunteer signs up for the opportunity")
def step_volunteer_signs_up(context):
    if context.logged_in and context.open_slots > 0:
        context.registered = True
        context.message = "Sign-up confirmed"
    else:
        context.registered = False

@when("the volunteer tries to sign up for the opportunity")
def step_volunteer_tries_to_sign_up(context):
    if context.open_slots <= 0:
        context.registered = False
        context.message = "Opportunity is full"

@then("the system should register the volunteer")
def step_system_registers_volunteer(context):
    assert context.registered is True

@then("the system should show a confirmation message")
def step_system_shows_confirmation(context):
    assert context.message == "Sign-up confirmed"

@then("the system should not register the volunteer")
def step_system_does_not_register(context):
    assert context.registered is False

@then("the system should show a message that the opportunity is full")
def step_system_shows_full_message(context):
    assert context.message == "Opportunity is full"