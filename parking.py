# parking.py - parking cash register

# price rules (Toman): change them only here
FREE_MINUTES = 15
FIRST_HOUR = 20_000
NEXT_HOUR = 15_000
DAILY_CAP = 150_000   # the most one car can pay

car_count = 0
free_count = 0
total_income = 0
max_fee = -1          # -1 so that even a free car (0) can be the highest
max_plate = ""

print("=" * 40)
print("   Parking Cash Register")
print("=" * 40)
print('Type "end" as the plate to finish.')

while True:
    print()
    plate = input("Plate: ").strip()

    if plate == "end":
        break
    if plate == "":
        print("Plate cannot be empty.")
        continue   # go back and ask for the plate again

    # ask again until the minutes are a positive whole number
    while True:
        text = input("Minutes parked: ").strip()
        if text.isdecimal() and int(text) > 0:
            minutes = int(text)
            break
        print("Please enter a positive whole number.")

    # calculate the fee
    if minutes <= FREE_MINUTES:
        fee = 0
    else:
        hours = (minutes + 59) // 60   # round hours up
        fee = FIRST_HOUR + (hours - 1) * NEXT_HOUR
        if fee > DAILY_CAP:
            fee = DAILY_CAP

    print(f"{plate}: {minutes} minutes, fee = {fee:,} Toman")

    # update the totals
    car_count += 1
    total_income += fee
    if fee == 0:
        free_count += 1
    if fee > max_fee:
        max_fee = fee
        max_plate = plate

# final report
print()
if car_count == 0:
    print("No cars were recorded.")
else:
    average = total_income / car_count
    print("=" * 40)
    print("                REPORT")
    print("=" * 40)
    print(f"{'Cars':<14}: {car_count:>12}")
    print(f"{'Free cars':<14}: {free_count:>12}")
    print(f"{'Total income':<14}: {total_income:>12,} Toman")
    print(f"{'Highest fee':<14}: {max_fee:>12,} Toman  ({max_plate})")
    print(f"{'Average fee':<14}: {average:>12,.2f} Toman")
