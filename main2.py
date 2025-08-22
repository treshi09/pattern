#Write a program to demonstrate a Floyd triangle pattern?

no_of_lines = int(input("Enter the number of lines you want: "))
count = 1
for i in range(1,no_of_lines+1):
    for j in range(i):
        print(count, end=" ")
        count = count + 1
    print()