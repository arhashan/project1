num = [10 , 12 , 45 , 23, 54 , 73 , 50]

for e in num:
    if e % 2 == 0:
        print(e)


num.sort()
print(num)



num.sort(reverse = True)
print(num)

sum = 0
for e in num:
    if e % 5 != 0:
     sum = sum + e

print(sum)




sum = 0
for e in num:
    if e % 5 == 0:
     sum = sum + e

print(sum)



print(num[2:4])


del num



numbers = [-1, 1 ,-1,1,1,1,1,-1]

#check if the numbers product is negative make the product of this numbers positive using loop 


neg = 0
pro = 1 

numbers = [-1, 1 ,-5,1,1,1,1,-3]
for n in numbers:
   if n < 0:
      neg = neg+1   # 0 + 1 = 1 ,neg = 1 
   
   pro = pro * n    # 1 * -1 = -1 , pro = -1 * 1 = -1 * -5 = 5 

   
      
if ( neg % 2 == 1):
   print(pro * -1)
else:
   print(pro)
      
      

