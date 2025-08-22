#Write a program to demonstrate a right angle triangle pattern?

no_of_lines = int(input("Enter the number of lines you want: "))
for i in range(1,no_of_lines+1):
    for j in range(i):
        print("*", end=" ")
    print()