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
