# goalkeeper-stats
This program helps GK coaches keep track of their Keeper stats for match and recruiting projects.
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
