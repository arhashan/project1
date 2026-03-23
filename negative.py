

# numbers = [-1, 1 ,-5,1,1,1,1,-3]
# neg = 0 
# pro = 1 
# for n in numbers:
#    if n < 0:
#       neg = neg+1   # 0 + 1 = 1 ,neg = 1 
   
  # pro = pro * n    # 1 * -1 = -1 , pro = -1 * 1 = -1 * -5 = 5 

   
      
# if ( pro < 0 ):
#    print(pro)
#    print(pro * -1)
# else:
#    print(pro)



#home work ............................................................................................
# make a list with 5 numbers . 
#1. find the average of those numbers. 
#2. find the highest number and the second highest number 
#3. multiply by 10 all the numbers and print the list 
#4. make a list with 5 strings 
#5. make a sentence with the strings . any sentence with the strings will be accepted.
#......................................................................................................   


#1

num = [0 , 4 , 7 , 8 , 6]
sum = 0
for n in num:
    sum = sum + n

print(sum / 5 )




#2
num = [0 , 4 , 7 , 8 , 6]
num.sort(reverse = True)
Highest_num = num[0]
second_highest_num = num[1]
print(Highest_num)
print(second_highest_num)





#3
num = [0 , 4 , 7 , 8 , 6]
newNum =[]
for s in num:
 s= s * 10
 newNum.append(s)

print(newNum)
#output :[0,40,70,80,60]


#3
num = [100 , 4 , 7 , 8 , 6 , 10 , 25]

for i in range(len(num)):  # 0 1 2 3 4 5 6
  num[i]= num[i] * num[i] 


print(num)
#output :[0,40,70,80,60]

# for i in range(2,10) :
#    print(i)



#4
name = ["Arha" , "David" , "Harry" , "Marry" , "Henry"]
print(name)



#5
name = ["Arha" , "David" , "Harry" , "Marry" , "Henry"]
for i in name:
  



