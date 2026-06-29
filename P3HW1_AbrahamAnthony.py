 # Your Name: Antony Abraham
 # Date: 29 JUNE 2026
 # Assignment Name: P3HW1_Debugging
 # A brief description of the project: This program takes a number grade , determines average and displays letter grade for average.

# Enter grades for six modules

mod_1 = float(input('\nEnter grade for Module 1: '))
mod_2 = float(input('Enter grade for Module 2: '))
mod_3 = float(input('Enter grade for Module 3: '))
mod_4 = float(input('Enter grade for Module 4: '))
mod_5 = float(input('Enter grade for Module 5: '))
mod_6 = float(input('Enter grade for Module 6: '))


# add grades entered to a list

grades = [mod_1, mod_2, mod_3, mod_4, mod_5,mod_6]

# TO DO: determine lowest, highest, sum, and average for grades

low = min(grades)
high = max(grades)
sum = sum(grades)
avg = sum / len(grades)

# Results Section: 
#-----------------

sym = '-'
line = sym * 15
footer = sym * 37

# Use the print statement and available functions to find the lowest grade (min() function), highest grade (max() function), 
# sum of grades (sum() function), and average grade (sum() function divided by len() function), and display the results in the required format.

print(f"\n{line}Results{line}") # Print a line of dashes, followed by the title "Results", and another line of dashes to create a header for the results section.

print(f'{"Lowest Grade:":<20} {low}') # Print the lowest grade in the list
print(f'{"Highest Grade:":<20} {high}') # Print the highest grade in the list
print(f'{"Sum of Grades:":<20} {sum}') # Print the sum of grades
print(f'{"Average Grade:":<20} {avg:.2f}') # Print the grades' average with two decimal positions only
print(f'{footer}\n') # Print a line of dashes to create a footer for the results section.

# determine letter grade for average

if avg >= 90:
    print('Your grade is: A\n')
elif avg >= 80 and avg <= 89:
    print('Your grade is: B\n')
elif avg >= 70 and avg <= 79:
    print('Your grade is: C\n')
elif avg >= 60 and avg <= 69:
    print('Your grade is: D\n')
else:
    print('Your grade is: F\n') 
