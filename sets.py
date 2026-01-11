basketball = {'Shriyans','Kishore','Swapna','Veekshith','Ragesh','Bimdu','Neelu'}
batminton = {'Shriyans','Tom','Swapna','Hasini','Ragesh','Binni','Kaushik'}

print(type(basketball))
print(type(batminton))

#uniq names in both the groups
print(basketball.union(batminton))
#people who play both basketball and batminton
print(basketball.intersection(batminton))
#people who like basketball but they do not play batminton
print(basketball.difference(batminton))
#people who like batminton but they do not play basketball
print(batminton.difference(basketball))
#poeple who play only one game 
print(basketball.symmetric_difference(batminton))