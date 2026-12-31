file = open('first_file.txt', 'w')
file.close()
num = 0
found = False
while True:
    try:
        register = int(input('enter how much people u want to register: '))
        break
    except ValueError:
        print('not a real number to use !')


while num < register:
        file = open('first_file.txt', 'a')
        name = input('enter your name plz sir: ')
        while  name.isdigit() == True or not name :

                print('!ther is smth wrong mate!')
                name = (input('enter your name: '))
        while True:
                    try :
                        age = float(input('enter your age plz sir: '))
                        break
                    except ValueError:
                        print('valueerror')
            
        file.write(name +'\n')
        file.write(str(age) + '\n')        
        file.close()
        num = num + 1        

            
file = open('first_file.txt', 'r')
content = file.read()
people = content.splitlines()
student = input('enter the name of the student u want : ')
while student.isdigit() == True or not student:
       student = input('enter the name of the student u want : ')
for index, i in enumerate(people):
    if i == student :
            print(i)
            print(people[index + 1])
            found = True

if not found:
          print('there is a problem student not found') 
        
file.close()


#so for index, i in enumerate()=====> give u the i which the name and the strings but give u the indexs too
#no we have name.isdigit()

