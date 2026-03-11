s = input("enter a word of your own please : ")
c = input("please enter a character : ")
i = 0
count = 0
while(i < len(s)):
    if(s[i] == c):
        count = count + 1
    i = i + 1  
print("the total Number of times ",c," has occurred = ",count)