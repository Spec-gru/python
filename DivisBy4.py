divis_by_4 = 0
undivis_by_4 = 0
total_entries = 0
while True:
    num_To_test = input("Please enter an integer here: ")
    try:
        num_To_test = int(num_To_test)
        total_entries+=1
    except ValueError:
        print("INPUT IS NOT AN INTEGER, ENTER A VALID INTEGER.")
        continue
    if num_To_test % 4 != 0:
        print(f"{num_To_test} is not divisible by 4")
        undivis_by_4 = undivis_by_4 +1
    else:
        print(f"{num_To_test} is divisible by 4")
        divis_by_4 = divis_by_4 +1
    plyr_choice = input("Do you wish to try again? Y/N: ")
    if plyr_choice .lower()== "n":
        print(f" The entries that were divisible by 4 were: {divis_by_4}")
        print(f" The entries that were not divisible by 4 were: {undivis_by_4}")
        print(f" The total number of entries was were: {total_entries}")
        total_entries = divis_by_4 + undivis_by_4
        break
    elif plyr_choice .lower() == "y":
        continue