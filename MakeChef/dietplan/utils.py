def calculate_bmr(weight, height, age, gender):
    if gender == 'male':
        return (10 * weight) + (6.25 * height) - (5 * age) + 5
    else:
        return (10 * weight) + (6.25 * height) - (5 * age) - 161

def calculate_daily_calories(bmr, goal):
    if goal == 'loss':
        return bmr - 500
    elif goal == 'gain':
        return bmr + 500
    return bmr