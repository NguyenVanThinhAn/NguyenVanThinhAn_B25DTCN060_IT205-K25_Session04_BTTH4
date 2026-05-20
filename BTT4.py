turn_avaiable = 5
luck_number = 67
is_win = False

for i in range(1,turn_avaiable + 1):
    guess_number = float(input(f"Lượt {i} - Nhập số của bạn: "))
    if luck_number > guess_number:
        print("Gợi ý: số của bạn nhỏ hơn may mắn")
    elif luck_number < guess_number:
        print("Gợi ý: số của bạn lớn hơn may mắn")
    else:
        is_win = True
        break

if not is_win:
    print("Bạn đã hết lượt đoán")
else:
    print("Bạn đã thắng")