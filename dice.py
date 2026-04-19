import random

def roll_die(sides):
    return random.randint(1, sides)

def roll_dice(dice_number, die_sides, modifier):
    rolls = []
    total = 0
    for _ in range(dice_number):
        value = roll_die(die_sides)
        rolls.append(value)
        total += value
    result = total + modifier
    return rolls, result

def get_min_result(dice_number, die_sides, modifier):
    return dice_number * 1 + modifier

def get_max_result(dice_number, die_sides, modifier):
    return dice_number * die_sides + modifier

def get_avg_result(dice_number, die_sides, modifier):
    min_val = dice_number * 1 + modifier
    max_val = dice_number * die_sides + modifier
    return (min_val + max_val) / 2

def format_roll_description(dice_number, die_sides, modifier):
    sign = "+" if modifier >= 0 else ""
    return f"{dice_number}к{die_sides}{sign}{modifier}"