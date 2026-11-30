#1
#list
list= [10,20,30,40,50]
print(list[0])
list[0] = 5
print(list[0:3])
list.append(55)
list.remove(30)
print(list)

#dictionary
food = {'apple':10,'banana':20,'grape':30,'peach':40}
print(food)
food['apple']=70
food['grape']=90
del food['peach']
print(food)

#set
set= (5,6,7,8,9,11)
print(set)

#tuple
car = (1,2,3,4,5,6,7,8)

print(car[0:5])

#2

#Lists can be changed, added to, or modified after creation while tuples cannot be changed after creation.
#Syntax: Lists use square brackets [], whereas tuples use parentheses ().

#3
location = {
    'USA': 1,
    'Canada': 2,
    'Mexico': 3,
    'China': 4,
    }
print(location.get('USA'))

#4

numbers = {1,2,3,4,5,6,7,8,9,9,9,10}
print(numbers)
#Sets in Python are designed to represent mathematical sets, which only store
#unique elements.