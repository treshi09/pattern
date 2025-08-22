#Write a program to reverse the numbers?

no_of_lines = int(input("Enter the number of lines you want: "))
for i in range(no_of_lines,0,-1):
    for j in range(i):
        print("*", end=" ")
    print()