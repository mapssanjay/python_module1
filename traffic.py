# Author Shaanvi kuShwaha
#This program shows traffic light simulation
#Simple to program to understand if and else conditions


light_color = input("Enter the color of Traffic light (red,yello,green)")
if light_color == "red":
    print("Stop your CAR")
elif light_color == "yellow":
    print("Slow down your CAR")
elif light_color == "green":
    print("Drive and Go")
else:
    print("You entered wrong light color") 