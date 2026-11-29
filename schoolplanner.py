# Algorithm to create a school planner for students


#Step 1: Print the welcome message: "=== Smart School Day Planner ===".

#Step 2: Use input() to ask for the day, weather, and homework status. Store each in a variable.

#Step 3: Print the plan header using the day variable in an f-string.

#Step 4: Write if-elif-else to classify the day type (weekend / Monday / Friday / other school day).

#Step 5: Write an if statement using AND to check sunny weather and homework done together.

#Step 6: Write an if statement using OR to check for rainy or cloudy weather.

#Step 7: Write an if statement using NOT to catch when homework is not done.

#Step 8: Write if-elif-else using AND, OR, and NOT combined to print the best plan message.

#Step 9: Print the closing message: "Plan complete! Have a wonderful day!"

#Step 10: Run the program with three different combinations of inputs to test all branches.


#program starts here

#Step 1: Print the welcome message: "=== Smart School Day Planner ===".
print("---Smart School Day Planner---")



#Step 2: Use input() to ask for the day, weather, and homework status. Store each in a variable.
day =input(" Your Day(Sunday to Saturday):")

weather = input ("Weather Status(Sunny, Rainy, Cloudy):")

homework_status = input("Enter your homework status (done or not done):")

#Step 3: Print the plan header using the day variable in an f-string.
print(f"plan for {day}")


#Step 4: Write if-elif-else to classify the day type (weekend / Monday / Friday / other school day).

if day == "Saturday" or day == "Sunday":
    print("It's a weekend! Enjoy your day off!")
elif day == "Monday":
    print("It's a Monday. Time to start the week!")
elif day == "Friday":
    print("It's Friday! Return all the library books and prepare for the weekend!")
elif day in ["Tuesday", "Wednesday", "Thursday"]:
    print("its school day , stay focused!")
else:
    print("It's a regular school day. Stay focused!")



#Step 5: Write an if statement using AND to check sunny weather and homework done together.
if weather == "Sunny" and homework_status == "done":
    print("Great day for outdoor activities!")


#Step 6: Write an if statement using OR to check for rainy or cloudy weather.
if weather == "Rainy" or weather == "Cloudy":
    print("Don't forget to carry an umbrella or raincoat!")


#Step 7: Write an if statement using NOT to catch when homework is not done.
if homework_status != "done":
    print("You have some time to complete your homework.")

#Step 8: Write if-elif-else using AND, OR, and NOT combined to print the best plan message.
if weather == "Sunny" and homework_status == "done":
    print("Perfect day for outdoor activities!")
elif weather == "Rainy" or weather == "Cloudy":
    print("Stay indoors and focus on your studies.")
else:
    print("Make the most of your day!")

#Step 9: Print the closing message: "Plan complete! Have a wonderful day!"
print("Plan complete! Have a wonderful day!")


#Step 10: Run the program with three different combinations of inputs to test all branches.
    



