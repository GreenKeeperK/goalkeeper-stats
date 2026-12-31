''' This program will keep track of Goal Keeper stats for scouts and coaches'''

#define resusable functions
# these two make sure we can not have negative numbers
def get_nonnegative_int(prompt):
    while True:
        try:
            number = int(input(prompt))
            if number < 0:
                print("Number can not be negative")
            else:
                return number
        except ValueError:
            print("Please enter a valid number.")

def get_nonnegative_float(prompt):
    while True:
        try:
            number = float(input(prompt))
            if number < 0:
                print("Number can not be negative")
            else:
                return number
        except ValueError:
            print("Please enter a valid whole number.")

# This is the formula we are using to calculate all kick distances            
def calculate_distance(kick_type):
    kicks_taken = get_nonnegative_int(f"How many {kick_type}s did {keeper_name} take?\n")
    total_distance = 0
    kick_distances = []

    
    for kick_number in range(1, kicks_taken + 1):
        distance = get_nonnegative_float(f"How far did {kick_type} # {kick_number} go in yards?\n")
        total_distance += distance
        kick_distances.append(distance)
        
    #print(kick_distances)
    if kicks_taken > 0:
        longest_kick = kick_distances [0]
        shortest_kick = kick_distances [0]
        
        for i in range(len(kick_distances)):
            if kick_distances[i] > longest_kick:
                longest_kick = kick_distances[i]
                
            if kick_distances[i] < shortest_kick:
                shortest_kick = kick_distances[i]
                
        average_distance = total_distance / kicks_taken
    
        print(f"Average {kick_type} distance is {average_distance:.1f} yards")
        print(f"{keeper_name}'s longest {kick_type} is {longest_kick:.1f} yards")
        print(f"{keeper_name}'s shortest {kick_type} is {shortest_kick:.1f} yards")
        
    else:
        print(f"Average {kick_type} distance is N/A")
    return kicks_taken

# This is defining how we track all distrobutions and whether they are succesful or not

def distro_track(distro_type,distro_attempted):
    distro_successful = 0
    
    for distro_number in range(1, distro_attempted + 1):
        prompt = f"Did {distro_type} #{distro_number} result in a positive outcome? (Y/N)\n"
        outcome = input(prompt)
            
        while outcome != "Y" and outcome != "y" and outcome != "N" and outcome != "n":
            print(" Answer must be Y or N")
            outcome = input(prompt)
        
        if outcome == "Y" or outcome == "y":
            distro_successful += 1
            
    distro_unsuccessful = distro_attempted - distro_successful
    print("=" * 36)
    print(f"       {distro_type} Statistics")
    print("=" * 36)
    print(f"Goalkeeper:          {keeper_name}")
    print(f"Total Attempts:      {distro_attempted}")
    print(f"Positive Outcomes:   {distro_successful}")
    print(f"Negative Outcomes:   {distro_unsuccessful}")

    if distro_attempted > 0:
        distro_percentage = (distro_successful / distro_attempted) * 100
        print(f"Success Percentage:  {distro_percentage:.1f}%")
    else:
        print("Success Percentage:  N/A")

    print("=" * 36)
    
    
    



print("Welcome to GK stat tracker")


#ask user for Keeper's name
keeper_name = input("What is the name of the Keeper you are tracking?\n")
print(f"Goalkeeper: {keeper_name} ")
# Now let's do the match date / opponent /minutes played

match_date = input("What is the date of the match in YYYY-MM-DD format?\n")
print(f"Date of Match:{match_date}")

opponent = input("Who is the opponent?\n")
print(f"The opponent is:{opponent}")

minutes_played = get_nonnegative_float(f"How many minutes did {keeper_name} play?\n")

#Now let's figure save percentage#

shots_on_target =get_nonnegative_int(f"How many shots on target did {keeper_name} face?\n")
saves = get_nonnegative_int(f"How many saves did {keeper_name} make?\n")
while saves > shots_on_target:
    print("Saves can not be greater than shots on target")
    saves = get_nonnegative_int(f"How many saves did {keeper_name} make?\n")
        
if shots_on_target == 0:
    print(f"{keeper_name}'s save percentage is N/A")
else:
    save_percentage = (saves / shots_on_target) *100
    print(f"{keeper_name}'s save percentage is {save_percentage:.1f}%")
#Now let's add goals allowed
goals_allowed = shots_on_target - saves
print(f"Goals Allowed: {goals_allowed}")

#let's add Goal kicks and punts to the stats
goal_kicks = calculate_distance("Goal Kick")
punts = calculate_distance("Punt")
short_passes = get_nonnegative_int(f"How many short passes under 15yds did {keeper_name} make?\n")
long_passes = get_nonnegative_int(f"How many long passes over 15yds did {keeper_name} make?\n")
throws = get_nonnegative_int(f"How many Throws did {keeper_name} attempt?\n")
bowls = get_nonnegative_int(f"How many Bowls did {keeper_name} attempt?\n")

# Now let's track distrobution
distro_track("Short Pass under 15yds", short_passes)
distro_track("Long pass over 15yds", long_passes)
distro_track("Throw", throws)
distro_track("Punt", punts)
distro_track("Goal Kick", goal_kicks)
distro_track("Bowl", bowls)
