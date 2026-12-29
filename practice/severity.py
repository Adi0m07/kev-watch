while True:
    score = input("enter score or type quit to exit:")
    if score == "quit":
        break

    y = float(score)
    if y == 0:
        print("None")
    elif y >= 0.1 and y <= 3.9:
        print("Low")
    elif y >= 4.0 and y <= 6.9:
        print("Medium")
    elif y >= 7.0 and y <= 8.9:
        print("High")
    elif y >= 9.0 and y <= 10.0:
        print("Critical")
    
