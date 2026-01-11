shopping = ('flowers','Milk','shoes','carrot','pullover','ball')
print(type(shopping))
print(len(shopping))
for i in shopping:
    print(i)
print(shopping[3])
name,age,hobby,hight,weight,personality = ('Sriyans',16,'fitness',181,80,'naceguy')
print(name)
print(age)
print(hobby)
print(hight)
print(weight)
print(personality)

if 'carrot'in shopping:
    print('it exists ion the tuple')

if 'apple'not in shopping:
    print('it does not ion the tuple')

