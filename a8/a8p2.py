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
CMPUT 331 Assignment 8 Problem 2 Student Solution
March 2026
Author: Precious Ajilore
"""

from sys import flags
from a8p1 import vigenereKeySolver, decryptVigenere
import re
import math
from collections import Counter

def buildNgramModel(corpus: str, n: int):
    with open(corpus, 'r', encoding='utf-8') as f:
        text = f.read()
    
    # Remove non-alphabetic characters and convert to uppercase
    text = re.compile('[^A-Z]').sub('',text.upper())
    
    #the idea is to loop through the text and count the occurrences of each n-gram, 
    # then calculate the log probability of each n-gram and store it in a dictionary, 
    # and also calculate the floor score for unseen n-grams
    counts = Counter()
    for i in range(len(text) - n + 1):
        #get the n-gram starting at index i
        ngram = text[i:i+n]
        counts[ngram] += 1
    
    #calculate the total number of n-grams in the text
    total = sum(counts.values())

    scores ={}
    for ngram in counts:
        #for each n-gram, calculate the log probability and store it in the scores dictionary
        scores[ngram] = math.log10(counts[ngram] / total)
    
    floor = math.log10(0.01 / total)
    return scores, floor

def scoreText(text: str, ngram_scores: dict, floor: float, n:int):
    # Remove non-alphabetic characters and convert to uppercase
    text = re.compile('[^A-Z]').sub('',text.upper())
    score = 0

    #the idea is to loop through the text and for each n-gram, add the score of that n-gram to the total score, 
    # if the n-gram is not in the model, add the floor score instead
    for i in range(len(text) - n + 1):
        gram = text[i:i+n]
        score += ngram_scores.get(gram, floor)
    return score

def hackVigenere(ciphertext: str):
    """
    return a string containing the key to the cipher
    """
    n = 3
    
    # Build n-gram model from the corpus
    ngram_scores, floor = buildNgramModel('wells.txt', n)
    best_score = float('-inf')
    best_key = None

    # the idea is to try all key lengths from 1 to 10 and find the best key for each length, then choose the best key overall
    for keylength in range(1, 11):
        candidate_keys = vigenereKeySolver(ciphertext, keylength)

        # score each candidate key and keep track of the best one
        for key in candidate_keys:
            plaintext = decryptVigenere(ciphertext, key)
            score = scoreText(plaintext, ngram_scores, floor,n)

            #print(f"Key: {key}, Score: {score}")
            if score > best_score:
                best_score = score
                best_key = key

    return best_key

def test():
    # hackVigenere Tests
    ciphertext = "ANNMTVOAZPQYYPGYEZQPFEXMUFITOCZISINELOSGMMOAETIKDQGSYXTUTKIYUSKWYXATLCBLGGHGLLWZPEYXKFELIEUNMKJMLRMPSEYIPPOHAVMCRMUQVKTAZKKXVSOOVIEHKKNUMHMFYOAVVMITACZDIZQESKLHARKAVEUTBKXSNMHUNGTNKRKIETEJBJQGGZFQNUNFDEGUU"
    key = hackVigenere(ciphertext)
    assert key == "MAGIC"

    ciphertext = "AQNRXXXSTNSKCEPUQRUETZWGLAQIOBFKUFMGWIFKSYARFJSFWSPVXHLEMVQXLSYFVDVMPFWTMVUSIVSQGVBMAREKEOWVACSGYXKDITYSKTEGLINCMMKLKDFRLLGNERZIUGITCWJVGHMPFEXLDIGGFXUEWJIHXXJVRHAWGFYMKMFVLBKAKEHHO"
    key = hackVigenere(ciphertext)
    assert key == "SECRET"

    ciphertext = "JDMJBQQHSEZNYAGVHDUJKCBQXPIOMUYPLEHQFWGVLRXWXZTKHWRUHKBUXPIGDCKFHBZKFZYWEQAVKCQXPVMMIKPMXRXEWFGCJDIIXQJKJKAGIPIOMRXWXZTKJUTZGEYOKFBLWPSSXLEJWVGQUOSUHLEPFFMFUNVVTBYJKZMUXARNBJBUSLZCJXETDFEIIJTGTPLVFMJDIIPFUJWTAMEHWKTPJOEXTGDSMCEUUOXZEJXWZVXLEQKYMGCAXFPYJYLKACIPEILKOLIKWMWXSLZFJWRVPRUHIMBQYKRUNPYJKTAPYOXDTQ"
    key = hackVigenere(ciphertext)
    assert key == "QWERTY"

if __name__ == "__main__":
    test()