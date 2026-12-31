def prix_course(meter:int, time:int):

    if time < 0 or time > 23:
        return "time error"
    elif time >= 20 or time <= 6:
        night = meter * 1.5
        return  night
    else:
        return meter

assert prix_course(10,19) == 10
assert prix_course(10,20) == 15
assert prix_course(10,5)  == 15

print(f"payment due: {prix_course(10,5)} DH")