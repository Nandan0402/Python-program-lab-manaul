"""Q7) Write a program to count the numbers of characters in the string
and store them in a dictionary dat structure."""
string=input("Enter the the string:")
count={}
for char in string:
    count[char]=count.get(char,0)+1
print(count)
