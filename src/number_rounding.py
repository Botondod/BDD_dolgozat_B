def round_number(num, decimal_places):
    if(decimal_places == 0):
        return round(num)

    return round(num, decimal_places)

print(round_number(3.7, 0))

