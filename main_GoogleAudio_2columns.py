#-*- coding:utf-8 -*-
import pandas as pd
import os
import pyautogui
from time import sleep
import pyperclip

table = pd.read_excel("./ANKI/teste.xlsx")              # Open excel file
german_phrase = table.iloc[:, 1].dropna().tolist()      # Get all values from 'B' column except for blank values
portuguese_phrase = table.iloc[:, 2].dropna().tolist()  # Get all values from 'C' column except for blank values

sleep(3)                                            # Start Sleep - Avoid problems with mouse cursor 
for i in range(len(german_phrase)):

    pyperclip.copy(german_phrase[i])
    pyautogui.hotkey("ctrl", "v")
    pyautogui.hotkey("shift", "enter")
    pyautogui.hotkey("ctrl","t")                    # Open Awesome TTS
    sleep(0.8)
    pyautogui.hotkey("ctrl", "v")                   # Paste German phrase
    pyautogui.press("tab")
    pyautogui.press("tab")
    sleep(0.8)
    pyautogui.press("enter")                        # Insert the audio into card
    sleep(2)
    pyautogui.press("tab")                          # Tab for the answer side of the card
    pyperclip.copy(portuguese_phrase[i])
    pyautogui.hotkey("ctrl", "v")
    sleep(0.5)
    pyautogui.hotkey("ctrl", "enter")
    if i == 0:
        sleep(2)                                    # First sleep longer
    else:
        sleep(2)                                    # Sleep between insertions - Avoid errors and information loses