import dice

def get_positive_integer(prompt):
    while True:
        try:
            value = int(input(prompt))
            if value >= 1:
                return value
            else:
                print("Значення має бути більше або дорівнювати 1.")
        except ValueError:
            print("Будь ласка, введіть ціле число.")

def get_modifier(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Будь ласка, введіть ціле число.")

def main():
    print("Помічник для гравців у настільні ігри з гральними кістками\n")
    
    dice_number = get_positive_integer("Введіть кількість кісток: ")
    die_sides = get_positive_integer("Введіть кількість граней кожної кістки: ")
    modifier = get_modifier("Введіть поправку (ціле число, наприклад -3 або +5): ")
    
    rolls, result = dice.roll_dice(dice_number, die_sides, modifier)
    
    min_result = dice.get_min_result(dice_number, die_sides, modifier)
    max_result = dice.get_max_result(dice_number, die_sides, modifier)
    avg_result = dice.get_avg_result(dice_number, die_sides, modifier)
    
    description = dice.format_roll_description(dice_number, die_sides, modifier)
    
    print(f"\nКидок кісток {description}:")
    print(f"Значення кісток: {rolls}")
    print(f"Результат: {result}")
    print(f"Можливий діапазон [мін., сер., макс.]: [{min_result}, {avg_result}, {max_result}]")

if __name__ == "__main__":
    main()