#!/usr/bin/env python3

# ---------------------------------------------------------------
#
# CMPUT 331 Student Submission License
# Version 1.1
# Copyright 2026 Precious Ajilore
#
# Redistribution is forbidden in all circumstances. Use of this software
# without explicit authorization from the author is prohibited.
#
# This software was produced as a solution for an assignment in the course
# CMPUT 331 - Computational Cryptography at the University of
# Alberta, Canada. This solution is confidential and remains confidential
# after it is submitted for grading.
#
# Copying any part of this solution without including this copyright notice
# is illegal.
#
# If any portion of this software is included in a solution submitted for
# grading at an educational institution, the submitter will be subject to
# the sanctions for plagiarism at that institution.
#
# If this software is found in any public website or public repository, the
# person finding it is kindly requested to immediately report, including
# the URL or other repository locating information, to the following email
# address:
#
#          gkondrak <at> ualberta.ca
#
# ---------------------------------------------------------------
"""
CMPUT 331 Assignment 8 Problem 1 Student Solution
March 2026
Author: Precious Ajilore
"""


from sys import flags
import re
import itertools


LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'

ENG_LETT_FREQ = {'E': 0.1270, 'T': 0.0906, 'A': 0.0817, 'O': 0.0751, 'I': 0.0697, 'N': 0.0675, 'S': 0.0633, 'H': 0.0609, 
                 'R': 0.0599,  'D': 0.0425, 'L': 0.0403, 'C': 0.0278, 'U': 0.0276, 'M': 0.0241, 'W': 0.0236, 'F': 0.0223, 
                 'G': 0.0202,  'Y': 0.0197, 'P': 0.0193, 'B': 0.0129, 'V': 0.0098, 'K': 0.0077, 'J': 0.0015, 'X': 0.0015, 
                 'Q': 0.0010,  'Z': 0.0007}

def getLetterFrequency(message: str):
    # Returns a dictionary of letter frequencies in the message
    # Divide each letter count by total number of letters in the message to get it's frequency
    letterCount = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'E': 0, 'F': 0, 'G': 0, 'H': 0, 
                   'I': 0, 'J': 0, 'K': 0, 'L': 0, 'M': 0, 'N': 0, 'O': 0, 'P': 0, 
                   'Q': 0, 'R': 0, 'S': 0, 'T': 0, 'U': 0, 'V': 0, 'W': 0, 'X': 0, 
                   'Y': 0, 'Z': 0}
    
    # Remove nonalphabetic characters and convert to uppercase
    message = re.compile('[^A-Z]').sub('',message.upper())

    #TODO: keep track of the total number of letters in the message to calculate frequencies at the end
    total_letters = 0

    for char in message:
        if char in letterCount:
            letterCount[char] += 1
            total_letters += 1

    if total_letters == 0:
        return letterCount
    
    #calculate frequencies
    for letter in letterCount:
        letterCount[letter] /= total_letters

    return letterCount

def getSubsequences(ciphertext: str, keylen: int):
    # This function takes in a ciphertext as a string and a key length as a int for its parameters
    # This function will return list of lists containing the characters in each subsequence
    """
    the trick is that the group that the character belongs to is determined by the index % keylen
    0 % 3 = 0
    1 % 3 = 1
    2 % 3 = 2
    3 % 3 = 0
    4 % 3 = 1
    5 % 3 = 2
    """

    subsequences = [[] for _ in range(keylen)]

    for i in range(len(ciphertext)):
        subsequences[i % keylen].append(ciphertext[i])

    return subsequences

def calculateTopIMC(subsequence: str):
    # Given a string, this function will calculate and return a list containing all 26 keys and their IMC values
    # Return a list of tuples containing key, IMC pairs from largest IMC to smallest
    # formula : sum over i=A to Z t(i) * e(i)
    # t(i) is the frequency of letter i in the decrypted subsequence
    # e(i) is the frequency of letter i in English text
    imc_values = []

    #try a candidate key letter 
    for keyletter in LETTERS:
        #decrypt the subsequence using that one letter key
        decrypted = decryptVigenere(subsequence, keyletter)

        #calculate the letter frequency of the decrypted subsequence
        letter_freq = getLetterFrequency(decrypted)

        imc = 0
        for letter in LETTERS:
            imc += letter_freq[letter] * ENG_LETT_FREQ[letter]
        imc_values.append((keyletter, imc))

    # Sort the IMC values in descending order and return the top 10
    imc_values.sort(key=lambda x: x[1], reverse=True)
    return imc_values


def decryptVigenere(ciphertext: str, key: str):
    # This function takes in a vigenere ciphertext and its key as the parameters
    # The decrypted message will be returned
    #plainn_index = (ciphertext_index - key_index) % 26
    #for a letter at position i, the matching key letter is key[i % len(key)]

    decryption = ''
    key = key.upper()
    keyIndex = 0

    for char in ciphertext:
        if char.upper() in LETTERS:
            #Get the 
            cipherIndex = LETTERS.find(char.upper())
            shift = LETTERS.find(key[keyIndex % len(key)])
            #Calculate the index of the decrypted character
            plainIndex = (cipherIndex - shift) % 26
            plain_char = LETTERS[plainIndex]

            #Preserve the case of the original character
            if char.islower():
                decryption += plain_char.lower()
            else:
                decryption += plain_char
            
            keyIndex += 1
        else:
            decryption += char

    return decryption

def vigenereKeySolver(ciphertext: str, keylength: int):
    """
    return a list of the ten most likely keys
    split the ciphertext into subsequences 
    for each subsequence, get the top candidate letters by IMC
    combine those candidate letters into full keys
    score each full key using the total IMC
    return the best 5 keys
    """
    # Remove nonalphabetic characters in ciphertext
    ciphertext = re.compile('[^A-Z]').sub('',ciphertext.upper())

    #get the subsequences
    subsequences = getSubsequences(ciphertext, keylength)

    top_imc_candidates = []

    for subseq in subsequences:
        imc_candidates = calculateTopIMC(''.join(subseq))
        top_imc_candidates.append(imc_candidates[:4]) # Get the top 4 candidates for each subsequence
    
    candidate_keys = []

    for combination in itertools.product(*top_imc_candidates):
        key = ''.join(pair[0] for pair in combination) # Get the key letters from the combinations
        total_imc = sum(pair[1] for pair in combination) # Get the total IMC for the key
        candidate_keys.append((key, total_imc))

    candidate_keys.sort(key=lambda x: x[1], reverse=True) # Sort by total IMC

    best_keys = [key for key, imc in candidate_keys[:5]] # Get the top 5 keys
    return best_keys


def test():
    

    
    
    # decrypt Vigenere test
    assert decryptVigenere("gijmskoxmmqnexrrvcoxfbicyrc", "key").lower() == 'welcometocmputthreethreeone'

    # getLetterFrequency test
    assert getLetterFrequency("BEEF")['B'] == 0.25

    # getSubsequences test
    assert getSubsequences("UNIVERSITY", 3) == [["U", "V", "S", "Y"], ["N", "E", "I"], ["I", "R", "T"]]

    # calculateTopIMC test
    assert calculateTopIMC("QQQABCQQQ")[0][0] == "M"

    # vigenereKeySolver Tests
    ciphertext = "QPWKALVRXCQZIKGRBPFAEOMFLJMSDZVDHXCXJYEBIMTRQWNMEAIZRVKCVKVLXNEICFZPZCZZHKMLVZVZIZRRQWDKECHOSNYXXLSPMYKVQXJTDCIOMEEXDQVSRXLRLKZHOV"
    best_keys = vigenereKeySolver(ciphertext, 5)
    assert best_keys[0] == "EVERY"

    ciphertext = "VYCFNWEBZGHKPWMMCIOGQDOSTKFTEOBPBDZGUFUWXBJVDXGONCWRTAGYMBXVGUCRBRGURWTHGEMJZVYRQTGCWXF"
    best_keys = vigenereKeySolver(ciphertext, 6)
    assert best_keys[0] == "CRYPTO"
    

if __name__ == "__main__":
    test()

