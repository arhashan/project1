
friends = ["Alan" , "Mary" , "David " , "Harry " , '!' , 3 , 4]
friends.insert(4, "Shan")
print(friends)
mul = friends[2] * 10
print(mul)
full = friends[3] + friends[0]
print(full)
del friends[2]
print(friends)
friends[5] = 300 
friends[6] = 400
print(friends)
friends.pop()
print(friends)

for ele in friends :
  print(ele)


name = ["shan" , "arha" , "jon" , "abcde"]

name.sort()
print(name)
name.sort(reverse=True)
print(name)

# copyList = name.copy()
copyList = list(name)
print(copyList)