#-*- coding:utf-8 -*-
import pandas as pd
import os
import pyautogui
from time import sleep
import pyperclip

table = pd.read_excel("./ANKI/teste.xlsx")          # Open excel file
all_phrases = table.iloc[:, 1].dropna().tolist()    # Get all values from 'B' column except for blank values

german_phrase = []
portuguese_phrase = []
for i in range(len(all_phrases)):
    if i == 0 or i % 2 == 0:                        # Even Index is German
        portuguese_phrase.append(all_phrases[i])
    else:                                           # Odd Index is Portuguese 
        german_phrase.append(all_phrases[i])

sleep(3)                                            # Start Sleep - Avoid problems with mouse cursor 
audio_files = os.listdir("./ANKI/Test")             # Path to audio folder
for i in range(len(portuguese_phrase)):
    pyperclip.copy(portuguese_phrase[i])
    pyautogui.hotkey("ctrl", "v")
    pyautogui.press("tab")                          # Tab for the answer side of the card
    pyperclip.copy(german_phrase[i])
    pyautogui.hotkey("ctrl", "v")
    pyautogui.hotkey("shift", "enter")
    pyautogui.hotkey("F3")                          # Open file search in ANKI
    path = str("C:\\Users\\brunogo\\Desktop\\bruno\\MERCEDES-BENZ\\ANKI\\Test") 
    pyperclip.copy(f"{path}\{audio_files[i]}")      # The exact path and audio name
    pyautogui.hotkey("ctrl", "v")                   # Paste in the search bar
    sleep(0.3)
    pyautogui.press("tab")
    pyautogui.press("tab")
    pyautogui.press("enter")                        # Insert the audio file into card
    sleep(0.2)
    pyautogui.hotkey("ctrl", "enter")
    if i == 0:
        sleep(2)                                      # Sleep between insertions - Avoid errors and information loses
    else:
        sleep(0.6)