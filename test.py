#-*- coding:utf-8 -*-
import pandas as pd
import os
import pyautogui
import pyperclip
from time import sleep

table = pd.read_excel("./ANKI/teste.xlsx")          # Open excel file
all_phrases = table.iloc[:, 1].dropna().tolist()    # Get all values from 'B' column except for blank values

german_phrase = []
portuguese_phrase = []
for i in range(len(all_phrases)):
    if i == 0 or i % 2 == 0:                        # Even Index is German
        german_phrase.append(all_phrases[i])
    else:                                           # Odd Index is Portuguese 
        portuguese_phrase.append(all_phrases[i])

print(german_phrase)
print(portuguese_phrase)
