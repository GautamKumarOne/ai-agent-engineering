from gk_tools import get_current_time, roll_dice, generate_password

def execute_tools(user_input):
    if "time" in user_input.lower():
        return get_current_time()
    if "dice" in user_input.lower():
        return roll_dice()
    if "password" in user_input.lower():
        return generate_password()
    return None
