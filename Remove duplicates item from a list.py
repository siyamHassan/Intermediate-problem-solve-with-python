number = [10,10,20,20,30,40,30,50]
for a in number:
    if number.count(a)>1:
        number.remove(a)
    else:
        pass
print(number)
# output:[10, 20, 40, 30, 50]

#2.alternative
# i think it is the best way
another = [1,2,3,4,1,2,5,6,7,8,9,8,7,6]
x = list(set(another))
print(x)
# output:[1, 2, 3, 4, 5, 6, 7, 8, 9]

#3.alternative
ano = [12,3,3,4,1,2,3,23,12,3,12,3,2,5,6,7]
new = []
for a in ano:
    if a not in new:
        new.append(a)
print(new)
# output:[12, 3, 4, 1, 2, 23, 5, 6, 7]

#4.alternative way
country = ["bangladesh",'india',"swiden","pakistan","napal",'napal',"napal"]
n = []
for a in country:
    if a not in n:
        n.append(a)
print(n)
# output:['bangladesh', 'india', 'swiden', 'pakistan', 'napal']
