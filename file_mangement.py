file = open('first_file.txt', 'w')
file.close()
num = 0

while True:
    if num < 2 :
        file = open('first_file.txt', 'a')
        name = input('enter your name plz sir: ')
        age = float(input('enter your age plz sir: '))
        while True:
            if name.isdigit() == True or age.isdigit() == False:
                print('!ther is smth wrong mate!')
                name = (input('enter your name: '))
                age = input('enter your age')
            
            else:
                break
        file.write(name +'\n')
        file.write(age + '\n')        
        file.close()
        num = num + 1
    else:
        break

file = open('first_file.txt', 'r')
content = file.read()
people = content.splitlines()
student = input('enter the name of the student u want : ')
for index, i in enumerate(people):
    if i == student :
        print(i)
        print(people[index + 1])
file.close()
print(people)

#so for index, i in enumerate()=====> give u the i which the name and the strings but give u the indexs too
#no we have name.isdigit()

