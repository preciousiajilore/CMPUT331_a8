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
CMPUT 331 Assignment 8 Problem 3 Student Solution
March 2026
Author: Precious Ajilore
"""

from a8p2 import hackVigenere
from a8p1 import decryptVigenere
from sys import flags


def crackPassword(encrypted_file="password_protected.txt", output_file="plaintext.txt"):
    #read the ciphertext from the file
    with open(encrypted_file, 'r', encoding='utf-8') as f:
        ciphertext = f.read()


    # get the key with hackVigenere(ciphertext)
    key = hackVigenere(ciphertext)

    # decrypt with decryptVigenere(ciphertext, key)
    plaintext = decryptVigenere(ciphertext, key)

    #write the plaintext to the output file
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write(plaintext)



def test():
    crackPassword()

if __name__ == "__main__":
    test()