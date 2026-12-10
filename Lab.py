import random

currentDice = random.randint(1,6)

sidesOfADie = [1,2,3,4,5,6]

print("There are the sides to a die: ", sidesOfADie)
print("The current die number is: ", currentDice)

anotherWayToChooseInAList = random.choice(sidesOfADie)

print("This came from another way to choose within a list: ", anotherWayToChooseInAList)

import numpy

happyFace = [1,2,3,4]

smily = numpy.array(happyFace)

# Change
happyChar = ['1','b','c','d']
happyChar1 = ["Words", "to", "speak"]
happyBools = [True, False, True]
happyBools2 = [[1,2,3], [True, False, True], ["words"]]

print("Hello World")
print(happyBools2)

print(smily)

#Week Assignment pt 1
#Thinking of doing the blinker of a car through python. Could be easy ish and set a for loop to go for x amount of times printed(Basically showing the flashes)

#Changeable number of flashes for later
numberOfFlashes = 10

#Getting direction in which user moved wheel
userInput = input()

#Only allows input when userInput is exactly one of the following
if userInput == "right" or userInput == "Right":
    # Was messing around with while and for loops but found a better way to increase the number of times a word is printed by * multiplying the print statement
    #       while i == numberOfFlashes:
    print("Right Flash! " * numberOfFlashes)
#Getting other directional input for the "flashes"    
elif userInput == "Left" or userInput == "left":
    print("Left Flash! " * numberOfFlashes )       

#When no correct input is given user must try again
else:
    print("Please input a valid direction. (Right or Left)")

    
#My check work to make sure input was given outputted correctly
# print(userInput)




#Dont forget assignemt




#Week assignment pt 2 
# ax^exp + bx + c
#Starting equation I would like to work on

#Need to see about importing any math libraries in order to incorporate the ^2 better. If not we can do the longer way
import math

#Create assignments for each part of the equation and get the inputs
#Also looking at documentation in a quick way to get only an integer input and wondered if I can just put int and the surround the input... Which works nice lol
print("What is the 'a' assignment")
aAssignment = int(input('-->'))

print("What is the 'b' assignment")
bAssignment = int(input('-->'))

print("What is the 'c' assignment")
cAssignment = int(input('-->'))

print("What is the exponent input")
expAssignment = int(input('-->'))

print("What is the 'x' input")
xAssignment = int(input('-->'))


#mTester = aAssignment ** bAssignment   (Leaving this here for reference that the first one is what gets powered)

#Test power multiplier? yeah lets print here
#Found out by luuck in math.exp that putting two ** symbols gets power.. which makes sense since its times itself neat
#print(mTester)

#Now to create our variable in math notation. May be easier to break down each section since it is separated by a '+' symbol

#Part 1   ax^exp             OOpsie I made the parenthesis in the wrong spot hehe pemdas
partOne = (aAssignment * xAssignment) ** expAssignment

#Part 2   bx

partTwo = bAssignment * xAssignment

#Part 3   c... kinda easy I guess lol
partThree = cAssignment #lol

#Final add in and print. Also adding a final look before doing the math 
print("This is your equation: (", aAssignment, "*", xAssignment, ") ^", expAssignment, "+ (", bAssignment, "*", xAssignment, ") + ", cAssignment)

#Final check doing math on phone then inputting final result

print("This is the result: ", partOne + partTwo + partThree)



#Part 5???
import math

x = int(input())

if x == 5:
    print(x, "is just right good job!")

elif x >= 6:
    print(x, "is too high")
    
else:
    print(x, "is too low")


###ASCII Encoding
alphabet = 'abcdefghijklmnopqrstuvwxyz'

a_Value = 'a'
b_Value = alphabet[1]
c_Value = alphabet[2] 

#userInput = input("Enter a word to encode: ")

#Used as a reference to show the ascii value of a and how to get the next and previous ascii values
'''
print(ord(a_Value) + 1);
print(ord(a_Value) - 1);
'''

#Encoding the alphabet

asciiValues = ord(a_Value) + 5

encodedAlphabet = chr(asciiValues) 


#Different for loops to print the encoded alphabet
for i in range(26):

    print("encoded alphabet: ", chr(asciiValues + i))



'''#Not needed anymore was just used to show the ascending alphabet values when used for ascii
for i in range(26):

    alphabet = chr(ord(a_Value) + i )

    print("index:", i, "alphabet: ", alphabet)
'''



#Decoding the alphabet 
for i in range(26):
    print("Decoded Index", i, ":" , chr((asciiValues - 5)+i))



'''
#Below is past reference for for loops and character encoding and decoding
for i in range(26):
    decodedAlphabet = chr(ord(a_Value) + i)
    print("index:", i, "decoded alphabet: ", decodedAlphabet)

'''


##Prop Logic



def propLogic(input_P, input_Q, input_R):

    input_PandQ = input_P and input_Q

    results = input_PandQ == input_R

    print(input_R, input_Q, input_R, results)

print("(P AND Q) <-> R   Bi-Conditional")

propLogic(True, True, True)
propLogic(True, False, True)
propLogic(True, True, False)
propLogic(True, False, False)
propLogic(False, True, True)
propLogic(False, False, True)
propLogic(False, True, False)
propLogic(False, False, False)

print("P --> (Q OR V)")


def extraPropLogic(P_Input, Q_Input, R_Input):

    Qinput_or_R_Input = Q_Input or R_Input

    extraResults = (not P_Input) or Qinput_or_R_Input

    print( P_Input, Q_Input, R_Input, extraResults)


extraPropLogic(True, True, True)
extraPropLogic(True, False, True)
extraPropLogic(True, True, False)
extraPropLogic(True, False, False)
extraPropLogic(False, True, True)
extraPropLogic(False, False, True)
extraPropLogic(False, True, False)
extraPropLogic(False, False, False)

#Week Assignment one
#Week Assignment pt 1
#Thinking of doing the blinker of a car through python. Could be easy ish and set a for loop to go for x amount of times printed(Basically showing the flashes)

print("Please input a valid direction. (Right or Left)")

#Changeable number of flashes for later
numberOfFlashes = 10

#Getting direction in which user moved wheel
userInput = input()


#Only allows input when userInput is exactly one of the following
if userInput == "right" or userInput == "Right":
    # Was messing around with while and for loops but found a better way to increase the number of times a word is printed by * multiplying the print statement
    #       while i == numberOfFlashes:
    print("Right Flash! " * numberOfFlashes)
#Getting other directional input for the "flashes"    
elif userInput == "Left" or userInput == "left":
    print("Left Flash! " * numberOfFlashes )       

#When no correct input is given user must try again
else:
    print("Please input a valid direction. (Right or Left)")

    
#My check work to make sure input was given outputted correctly
# print(userInput)




#Dont forget assignemt


#Week Assignment two
#Week assignment pt 2 
# ax^exp + bx + c
#Starting equation I would like to work on

#Need to see about importing any math libraries in order to incorporate the ^2 better. If not we can do the longer way
import math

#Create assignments for each part of the equation and get the inputs
#Also looking at documentation in a quick way to get only an integer input and wondered if I can just put int and the surround the input... Which works nice lol
print("What is the 'a' assignment")
aAssignment = int(input('-->'))

print("What is the 'b' assignment")
bAssignment = int(input('-->'))

print("What is the 'c' assignment")
cAssignment = int(input('-->'))

print("What is the exponent input")
expAssignment = int(input('-->'))

print("What is the 'x' input")
xAssignment = int(input('-->'))


#mTester = aAssignment ** bAssignment   (Leaving this here for reference that the first one is what gets powered)

#Test power multiplier? yeah lets print here
#Found out by luuck in math.exp that putting two ** symbols gets power.. which makes sense since its times itself neat
#print(mTester)

#Now to create our variable in math notation. May be easier to break down each section since it is separated by a '+' symbol

#Part 1   ax^exp             OOpsie I made the parenthesis in the wrong spot hehe pemdas
partOne = (aAssignment * xAssignment) ** expAssignment

#Part 2   bx

partTwo = bAssignment * xAssignment

#Part 3   c... kinda easy I guess lol
partThree = cAssignment #lol

#Final add in and print. Also adding a final look before doing the math 
print("This is your equation: (", aAssignment, "*", xAssignment, ") ^", expAssignment, "+ (", bAssignment, "*", xAssignment, ") + ", cAssignment)

#Final check doing math on phone then inputting final result

print("This is the result: ", partOne + partTwo + partThree)








