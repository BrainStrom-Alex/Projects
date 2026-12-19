import art

position = [1, 2, 3, 4, 5, 6, 7, 8, 9]
player = {
    "A": "X",
    "B": "O",
}
count = 0

print("Welcome to the Game")
print(art.logo)
print(art.game)

def user_input(u):
    while True:
        try:
            user__ = int(input(f"User {u} Enter a position from 1 to 9: ")) -1

            if 0 <= user__ <= 8:
                return user__
            else:
                print("Invalid position! Enter between 1 and 9.")
        except ValueError:
            print("Enter a valid position")


def winning(position):
    if position[0] == position[1] and position[2] == position[1]:
        return True, position[0]
    elif position[3] == position[4] and position[5] == position[4]:
        return True, position[3]
    elif position[6] == position[7] and position[8] == position[7]:
        return True, position[6]

    elif position[0] == position[3] and position[6] == position[3]:
        return True, position[0]
    elif position[1] == position[4] and position[7] == position[4]:
        return True, position[1]
    elif position[2] == position[5] and position[8] == position[5]:
        return True, position[2]

    elif position[0] == position[4] and position[8] == position[4]:
        return True, position[0]
    elif position[2] == position[4] and position[6] == position[4]:
        return True, position[2]

    else:
        return False


use = True
while use:
    for user in player:
        user_inp = user_input(user)
        while position[user_inp] == "X" or position[user_inp] == "O":
            print("Position already occupied! Try again.\n")
            user_inp = user_input(user)
        position[user_inp] = player[user]
        count += 1
        print(f"\n{position[0]} | {position[1]} | {position[2]}"
              f"\n----------\n{position[3]} | {position[4]} | {position[5]}"
              f"\n----------\n{position[6]} | {position[7]} | {position[8]}")
        if winning(position):
            if winning(position)[1] == "X":
                winning_team = "A"
            elif winning(position)[1] == "O":
                winning_team = "B"
            print(f"{winning_team} Won!")
            use = False
            break

        elif count == 9:
            print("Game Draw")
            use = False
            break

        else:
            continue
