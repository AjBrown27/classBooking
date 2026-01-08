run = True

def parse_bookings(parts):
    return parts[2:]

def bookings_to_line(user, password, bookings):
    return f"{user},{password}," + ",".join(bookings) + "\n"

def checkBooking(user, password, filename='users.txt'):
    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) < 5:
                    continue
                username, passwd = parts[0], parts[1]
                if username == user and passwd == password:
                    bookings = parse_bookings(parts)
                    return bookings
        return None
    except FileNotFoundError:
        print(f"File '{filename}' not found.")
        return None

def updateBooking(user, password, dayy, time, filename='users.txt'):
    updated = False
    new_lines = []
    new_booking = f"{dayy}-{time}"
    try:
        with open(filename, 'r') as file:
            lines = file.readlines()
        for line in lines:
            parts = line.strip().split(',')
            if len(parts) < 5:
                new_lines.append(line)
                continue
            username, passwd = parts[0], parts[1]
            if username == user and passwd == password:
                bookings = parse_bookings(parts)
                if new_booking in bookings:
                    print("You already have this booking.")
                    new_lines.append(line)
                    updated = True
                else:
                    if "None" in bookings:
                        idx = bookings.index("None")
                        bookings[idx] = new_booking
                        new_line = bookings_to_line(user, password, bookings)
                        new_lines.append(new_line)
                        print(f"Booking added: {new_booking}")
                        updated = True
                    else:
                        print("You have reached the maximum of 3 bookings.")
                        new_lines.append(line)
                        updated = True
            else:
                new_lines.append(line)
        if updated:
            with open(filename, 'w') as file:
                file.writelines(new_lines)
        else:
            print("User not found, booking not updated.")
    except FileNotFoundError:
        print(f"File '{filename}' not found.")

def displayBookings(bookings):
    print("Your current bookings:")
    for b in bookings:
        if b != "None":
            day, time = b.split('-', 1)
            print(f" - {day} at {time}")

monday = {
    "9-10":11,
    "10-11":12,
    "11-12":2,
    "1-2":7,
    "2-3":1,
    "3-4":5,
    "4-4:30":9
}

tuesday = {
    "9-10":7,
    "10-11":2,
    "11-12":5,
    "1-2":11,
    "2-3":7,
    "3-4":9,
    "4-4:30":1
}

wednesday = {
    "9-10":6,
    "10-11":13,
    "11-12":5,
    "1-2":1,
    "2-3":1,
    "3-4":4,
    "4-4:30":0
}

thursday = {
    "9-10":3,
    "10-11":8,
    "11-12":11,
    "1-2":0,
    "2-3":9,
    "3-4":2,
    "4-4:30":4
}

friday = {
    "9-10":7,
    "10-11":13,
    "11-12":6,
    "1-2":17,
    "2-3":9,
    "3-4":14,
    "4-4:30":19
}

saturday = {
    "9-10":1,
    "10-11":8,
    "11-12":6,
    "1-2":0,
    "2-3":5,
    "3-4":3,
    "4-4:30":0
}

def bookDay():
    dayChoice = input("What day would you like to book for? (Input a letter in brackets)\n(M)onday\n(Tu)esday\n(W)ednesday\n(Th)ursday\n(F)riday\n(S)aturday\n").strip().upper()
    if dayChoice == "M":
        daychoice = monday
        day = "monday"
    elif dayChoice == "TU":
        daychoice = tuesday
        day = "tuesday"
    elif dayChoice == "W":
        daychoice = wednesday
        day = "wednesday"
    elif dayChoice == "TH":
        daychoice = thursday
        day = "thursday"
    elif dayChoice == "F":
        daychoice = friday
        day = "friday"
    elif dayChoice == "S":
        daychoice = saturday
        day = "saturday"
    else:
        print("Invalid")
        return bookDay()
    print("\nHere are all times with the amount of spaces left, type in the time you would like exactly how it is. (e.g 9-10, 4-4:30)")
    for key, value in daychoice.items():
        print(f"{key}: {value}")
    timeChoice = input().strip()
    if timeChoice not in daychoice:
        print("Invalid time selected.")
        return bookDay()
    if daychoice[timeChoice] > 0:
        daychoice[timeChoice] -= 1
        return day, timeChoice
    else:
        print("I'm sorry, that time is fully booked.")
        return bookDay()

def addUser(user, password, filename='users.txt'):
    new_line = f"{user},{password},None,None,None\n"
    try:
        with open(filename, 'r') as file:
            for line in file:
                parts = line.strip().split(',')
                if len(parts) >= 2 and parts[0] == user:
                    print("User already exists. Cannot add duplicate.")
                    return False
    except FileNotFoundError:
        pass
    with open(filename, 'a') as file:
        file.write(new_line)
    print("Account created successfully.")
    return True

def main():
    global run
    run = True
    print("Welcome to FitApp!\n")
    while run:
        userChoice = input("Do you have an account? (Y/N): ").strip().upper()
        if userChoice == "Y":
            inputUser = input("What is your username? ").strip()
            passCheck = input("What is your password? ").strip()
            bookings = checkBooking(inputUser, passCheck)
            if bookings is None:
                print("Username or password incorrect, or user not found.")
                continue
            displayBookings(bookings)
            book_choice = input("Would you like to make a new booking? (Y/N): ").strip().upper()
            if book_choice == "Y":
                day, time_choice = bookDay()
                updateBooking(inputUser, passCheck, day, time_choice)
            else:
                print("Okay! See you at the class!")
            run = False
        elif userChoice == "N":
            userCreate = input("What would you like your username to be? ").strip()
            passCreate = input("What would you like your password to be? ").strip()
            if addUser(userCreate, passCreate):
                print("Please log in with your new account.")
        else:
            print("Invalid choice, please enter Y or N.")

if __name__ == "__main__":
    runLoop = True
    while runLoop:
        main()
        choice67 = str(input("Logged out\nWould you like to log-in again? (Y/N) "))
        if choice67.upper() == "Y":
            runLoop = True
        elif choice67.upper() == "N":
            print("Okay! See you at the class!")
            runLoop = False 
        else:
            print("Invalid Choice")