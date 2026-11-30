#problem 1

numbers = []
value = float(input('please enter a value (or enter 0 to end: '))
while value != 0:
    numbers.append(value)
    value = float(input('please enter a value (or enter 0 to end: '))

print(numbers)

range = max(numbers) - min(numbers)

print('range = ', range)

#Problem 2

inventory = {}
choice = ""

while choice != '7':
    print("\nCAMPUS TECHNOLOGY INVENTORY\n")
    print('1. Look up equipment')
    print('2. add new equipment')
    print('3. change equipment quantity')
    print('4. delete equipment')
    print('5. display complete inventory')
    print('6. display reorder report')
    print('7. quit')

    choice = input('\nplease enter your choice: ')

    if choice == '1':
        name = input('please enter equipment name: ')
        if name in inventory:
             print('Equipment Quantity: ', inventory[name])

        else:
             print('Equipment not found')

    elif choice == '2':
        name = input('please enter new equipment name: ')
        quantity = int(input('please enter new equipment quantity: '))
        inventory[name] = quantity
        print('equipment has been added')

    elif choice == '3':
        name = input('please enter equipment name: ')
        if name in inventory:
            quantity = int(input('please enter equipment quantity: '))
            inventory[name] = quantity
            print('equipment quantity has been added')

        else:
            print('equipment not found')

    elif choice == '4':
        name = input('please enter equipment name: ')
        if name in inventory:
            del inventory[name]
            print('equipment quantity has been deleted')
        else:
            print('equipment not found')

    elif choice == '5':
        print('\nComplete Inventory\n')

        for equipment , quantity in inventory.items():
            print(equipment,':', quantity)

    elif choice == '6':
        print('\nComplete Reorder Report (Quantity <= 5):')
        reorder_list = []
        for equipment , quantity in inventory.items():
            if quantity <= 5:
                print(equipment,':', quantity)
                reorder_list.append(equipment)
        if len(reorder_list) == 0:
                print('no equipment to order')

    elif choice == '7':
        print('\nQuit')

    else:
        print('please enter a valid choice 1-7')



