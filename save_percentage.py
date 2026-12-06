''' This program will keep track of Goal Keeper stats for scouts and coaches'''

print("Welcome to GK stat tracker")


#ask user for Keeper's name
keeper_name = input("What is the name of the Keeper you are tracking?\n")
print(f"Goalkeeper: {keeper_name} ")

#Now let's figure save percentage#

shots_on_target =int(input("How many shots on goal did the Keeper face?\n"))
saves =int(input("How many saves did the Keeper make?\n"))
if saves > shots_on_target:
    print("Saves can not be greater than shots on target")
elif shots_on_target == 0:
    print(f"{keeper_name}'s save percentage is N/A")
else:
    save_percentage = (saves / shots_on_target) *100
    print(f"{keeper_name}'s save percentage is {save_percentage:.1f}%")
#Now let's add goals allowed
    goals_allowed = shots_on_target - saves
    print(f"Goals Allowed: {goals_allowed}")
#let's add Goal kicks to the stats
goalkicks_taken = int(input("How many goal kicks were taken?\n"))
total_distance = 0

for kick_number in range(1, goalkicks_taken + 1):
    distance = float(input(f"How far did goal kick # {kick_number}go in yards?\n "))
    total_distance += distance
print(f"goal kicks taken:{goalkicks_taken}")
if goalkicks_taken > 0:
    average_distance = total_distance / goalkicks_taken
    print(f"average goal kick taken is: {average_distance:.1f}yards")
else:
    print("Average Goal kick distance N/A")

