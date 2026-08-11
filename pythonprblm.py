'''# 1//print palindrome
num= 1221

if str(num)==str(num)[::-1]:
    print("the number is palindrome")
else:
    print(" the number is not palindrome")'''





'''#2/ triangle pattern
n=9
for i in range(n):
    for j in range(i+1):
        print("*",end="")
    print()             '''        


#3/ length of string
'''str1="hello world"
print(len(str1))'''


#4/ print tables from 1 to 10
# for i in range(1,11):
#     for j in range(1,11):
#         print(i,"*",j,"=",i*j)
#     print()


#5/ find odd numbers among 20 to 80 prime numberes
# def is_prime(n):
#     if n <= 1:
#         return False
#     for i in range(2, int(n**0.5) + 1):
#         if n % i == 0:
#             return False
#     return True 