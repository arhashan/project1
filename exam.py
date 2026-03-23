#[10,20,-20 , 50 , -50,10 , 40]
# find the sum of the elements 
# find the smallest number from the list 
# find the largest number from the list 


sum = 0
num = [10,20,-20 , 50 , -50,10 , 40]
for i in num:
    sum = sum + i
  
    
print( "summation is : " , sum) 


# smallest = num[0]
# for n in num:
#     if( n < smallest): n = -20  smallest = 10
#         smallest = n  smallest = -20 

# print("smallest element : " , smallest )

largest = num[0]
for n in num:
    if(n > largest):
        largest = n
print("Largest element " , largest)







