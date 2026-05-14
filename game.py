import random, json
from datetime import datetime

print("Welcome To The Hide And Seek Game.".center(60))
print("How to play: You pick a location where you want to hide, and a searching squad\nwill come look for you. "
      "If they find you, you loose, otherwise you win.")
print("The location to hide at are: North, South, East, West, North-East, South-East, North-West, South-West, South-South.")
print("NOTE: You can pick a location by writing out the initials, e.g. N = North, S-E= South-East etc, no need to "
      "write it out in full.")
print()
def level_1():
    print("Welcome to Level One.")
    locations_to_hide = ["N", "S", "E", "W", "N-E", "S-E", "N-W", "S-W", "S-S"]
    print(f"At Level 1, your locations to hide are: {", ".join(locations_to_hide)}.")
    print(f"Stats:\nOdds of being found: 0.11\nGoodluck Soldier.")
    dictionary_location = {
        "N": "North",
        "S": "South",
        "E": "East",
        "W": "West",
        "N-E": "North-East",
        "S-E": "South-East",
        "N-W": "North-West",
        "S-W": "South-West",
        "S-S": "South-South"
    }
    count = 0
    i = 0
    while i < 5:
        user_location = input("Pick A Location: ").upper()
        computer_location = random.choice(locations_to_hide)
        if user_location in locations_to_hide and user_location != computer_location:
            if count == 4:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print()
                count += 1
                i += 1
            else:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print("Pick another location you want to hide.")
                print()
                count += 1
                i += 1
        elif user_location in locations_to_hide and user_location == computer_location:
            print(f"You have been found❌❌❌\nYour Hiding Location: {dictionary_location[user_location]}\n"
                  f"The Search Squad Location: {dictionary_location[computer_location]}")
            break
        else:
            print("Location not valid, read the game level instructions and try again.")
            continue
    if count == 5:
        return True, count
    else:
        return False, count


def level_2():
    print("You cleared level one.")
    print("Welcome to Level Two.")
    locations_to_hide = ["N", "S", "E", "W", "N-E", "S-E"]
    print(f"At Level two, your locations to hide has reduced, you can only hide at: {", ".join(locations_to_hide)}.")
    print(f"Stats:\nOdds of being found: 0.16\nGoodluck Soldier.")
    dictionary_location = {
        "N": "North",
        "S": "South",
        "E": "East",
        "W": "West",
        "N-E": "North-East",
        "S-E": "South-East"
    }
    count = 0
    i = 0
    while i < 5:
        user_location = input("Pick A Location: ").upper()
        computer_location = random.choice(locations_to_hide)
        if user_location in locations_to_hide and user_location != computer_location:
            if count == 4:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print()
                count += 1
                i += 1
            else:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print("Pick another location you want to hide.")
                print()
                count += 1
                i += 1
        elif user_location in locations_to_hide and user_location == computer_location:
            print(f"You have been found❌❌❌\nYour Hiding Location: {dictionary_location[user_location]}\n"
                  f"The Search Squad Location: {dictionary_location[computer_location]}")
            break

        else:
            print("Location not valid, read the game level instructions and try again.")
            continue
    if count == 5:
        return True, count
    else:
        return False, count


def level_3():
    print("You cleared level two.")
    print("Welcome to Level Three.")
    locations_to_hide = ["N", "S", "E", "W"]
    print(f"At Level three, your locations to hide has further reduced, you can only hide at: {", ".join(locations_to_hide)}.")
    print(f"Stats:\nOdds of being found: 0.25\nGoodluck Soldier.")
    dictionary_location = {
        "N": "North",
        "S": "South",
        "E": "East",
        "W": "West"
    }
    count = 0
    i = 0
    while i < 5:
        user_location = input("Pick A Location: ").upper()
        computer_location = random.choice(locations_to_hide)
        if user_location in locations_to_hide and user_location != computer_location:
            if count == 4:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print()
                count += 1
                i += 1
            else:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print("Pick another location you want to hide.")
                print()
                count += 1
                i += 1
        elif user_location in locations_to_hide and user_location == computer_location:
            print(f"You have been found❌❌❌\nYour hiding location: {dictionary_location[user_location]}\n"
                  f"The Search Squad Location: {dictionary_location[computer_location]}")
            break
        else:
            print("Location not valid, read the game level instructions and try again.")
            continue
    if count == 5:
        return True, count
    else:
        return False, count

def level_4():
    print("You cleared level three.")
    print("Welcome to Level Four.")
    locations_to_hide = ["N", "S", "E"]
    print(f"At Level four, your locations to hide has reduced even further, making it easier to spot, "
          f"you can only hide at: {", ".join(locations_to_hide)}.")
    print(f"Stats:\nOdds of being found: 0.33\nGoodluck Soldier.")
    dictionary_location = {
        "N": "North",
        "S": "South",
        "E": "East"
    }
    count = 0
    i = 0
    while i < 5:
        user_location = input("Pick A Location: ").upper()
        computer_location = random.choice(locations_to_hide)
        if user_location in locations_to_hide and user_location != computer_location:
            if count == 4:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print()
                count += 1
                i += 1
            else:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print("Pick another location you want to hide.")
                print()
                count += 1
                i += 1
        elif user_location in locations_to_hide and user_location == computer_location:
            print(f"You have been found❌❌❌\nYour Hiding Location: {dictionary_location[user_location]}\n"
                  f"The Search Squad location: {dictionary_location[computer_location]}")
            break

        else:
            print("Location not valid, read the game level's instructions and try again.")
            continue
    if count == 5:
        return True, count
    else:
        return False, count

def level_5():
    print("You cleared level four.")
    print("Welcome to Level Five.")
    locations_to_hide = ["N", "S"]
    print(f"At Level five, your locations to hide has reduced just two, now there's a one in two chances of you been found, "
          f"you can only hide at: {", ".join(locations_to_hide)}.")
    print(f"Stats:\nOdds of being found: 0.50\nGoodluck Soldier.")
    dictionary_location = {
        "N": "North",
        "S": "South"
    }
    count = 0
    i = 0
    while i < 5:
        user_location = input("Pick A Location: ").upper()
        computer_location = random.choice(locations_to_hide)
        if user_location in locations_to_hide and user_location != computer_location:
            if count == 4:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print()
                count += 1
                i += 1
            else:
                print(f"Perfect!!!✅✅✅ \nYou were unspotted by the search squad.\nSearch Squad Location: "
                      f"{dictionary_location[computer_location]}\nYour Location: {dictionary_location[user_location]}")
                print("Pick another location you want to hide.")
                print()
                count += 1
                i += 1
        elif user_location in locations_to_hide and user_location == computer_location:
            print(f"You have been found❌❌❌\nYour Hiding Location: {dictionary_location[user_location]}\n"
                  f"The Search Squad Location: {dictionary_location[computer_location]}")
            break

        else:
            print("Location not valid, read the game level instructions and try again.")
            continue
    if count == 5:
        return True, count
    else:
        return False, count

def restart_game():
    user_answer = input("Do you want to play again? Answer y/n: ").lower().strip()
    if user_answer == "y":
        return True
    elif user_answer == "n":
        return False
    else:
        print("Response not valid, type y/n for yes/no respectively.")
        return restart_game()

def next_step():
    user_reply = input("Do you want to perform another? Answer y/n: ")
    if user_reply == "y":
        return True
    elif user_reply == "n":
        return False
    else:
        print("Response not valid, enter y/n for yes or no respectively.")
        return next_step()

def score_record():
    with open("score.json", "r") as a:
        content = json.load(a)
    return tuple(content[k] for k in ["first_record", "second_record", "third_record", "fourth_record", "fifth_record"])

def update_score(level, last_round):
    with open("score.json", "r") as f:
        content = json.load(f)

    keys = ["first_record", "second_record", "third_record", "fourth_record", "fifth_record"]
    records = [content[k] for k in keys]

    # Find the right position to insert the new score
    insert_at = None
    for i, rec in enumerate(records):
        # Fill empty slot
        if rec["user_name"] == "empty":
            insert_at = i
            break
        # New score is better than this slot
        if level > rec["level"] or (level == rec["level"] and last_round > rec["round"]):
            insert_at = i
            break

    if insert_at is not None:
        user_name = input("New record! Enter your username: ").upper().strip()
        new_record = {"user_name": user_name, "level": level, "round": last_round}

        # Shift records down from insert_at, last one drops off
        for i in range(len(records) - 1, insert_at, -1):
            records[i] = records[i - 1]
        records[insert_at] = new_record

        # Write back to score.json
        for i, key in enumerate(keys):
            content[key] = records[i]
        with open("score.json", "w") as f:
            json.dump(content, f, indent=2)

        print("Your record has been saved!")

while True:
    print()
    user_action = input("Press 1 to start the game; 2 to view records; 3 to quit: ")
    if user_action.isdigit() and user_action == "1":
        state = level_1()
        if state[0]:
            print()
            state2 = level_2()
            if state2[0]:
                print()
                state3 = level_3()
                if state3[0]:
                    print()
                    state4 = level_4()
                    if state4[0]:
                        print()
                        state5 = level_5()
                        if state5[0]:
                            print("You successfully cleared level five, round 5.")
                            print("Congrats🥳🎉")
                            print("Save your record:")
                            player_name = input("Player Name: ")
                            date = datetime.now().strftime("%b %d, %Y")
                            time = datetime.now().strftime("%H:%M:%S")
                            details = (f"{player_name.title()} || Completed Level Five, Round Five || "
                                       f"Date Completed: {date}. At {time}.\n")
                            with open("record.txt", "a") as c:
                                c.write(details)
                            print(f"Your record has been saved, {player_name.title()}.")
                        else:
                            print("ooouch, so close... you lost!")
                            ## Checking to update score record
                            level = 5
                            last_round = state5[1] + 1
                            update_score(level, last_round)

                            ## Checking to restart game
                            user_response = restart_game()
                            if user_response:
                                continue
                            else:
                                break
                    else:
                        print("You Lost!")
                        ## Checking to update score record
                        level = 4
                        last_round = state4[1] + 1
                        update_score(level, last_round)

                        ## Checking to restart game
                        user_response = restart_game()
                        if user_response:
                            continue
                        else:
                            break
                else:
                    print("You Lost!")
                    ## Checking to update score record
                    level = 3
                    last_round = state3[1] + 1
                    update_score(level, last_round)

                    ## Checking to restart game
                    user_response = restart_game()
                    if user_response:
                        continue
                    else:
                        break
            else:
                print("You Lost!")
                ## Checking to update score record
                level = 2
                last_round = state2[1] + 1
                update_score(level, last_round)

                ## Checking to restart game
                user_response = restart_game()
                if user_response:
                    continue
                else:
                    break
        else:
            print("You Lost!")
            ## Checking to update score record
            level = 1
            last_round = state[1] + 1
            update_score(level, last_round)

            ## Checking to restart game
            user_response = restart_game()
            if user_response:
                continue
            else:
                break
        break
    elif user_action.isdigit() and user_action == "2":
        user_reply = input("Press 1 for Champions Record; 2 for General Record: ")
        if user_reply.isdigit() and user_reply == "1":
            with open("record.txt") as f:
                data = f.read()
            if data:
                print("The Champions who made it to the end are:")
                print(data)
            else:
                print("No record yet.")
            user_pick = next_step()
            if user_pick:
                continue
            else:
                break
        elif user_reply.isdigit() and user_reply == "2":
            records = score_record()
            keys = ["First", "Second", "Third", "Fourth", "Fifth"]
            for i, rec in enumerate(records):
                print(f"{keys[i]}: {rec['user_name']} | Level {rec['level']} | Round {rec['round']}")
            user_pick = next_step()
            if user_pick:
                continue
            else:
                break
        else:
            print("Response not valid, type 1 or 2.")
    elif user_action.isdigit() and user_action == "3":
        print("Game Terminated.", end="")
        break
    else:
        print("Response not valid, enter 1, 2 or 3.")
        continue
