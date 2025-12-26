import time
import sys
from colorama import init, Fore, Style
import pygame

# initialize colorama
init(autoreset=True)

# initialize pygame mixer
pygame.mixer.init()
pygame.mixer.music.load("bg_song.mp3")  
pygame.mixer.music.play(-1)  

lyrics = [
    "ඇස් කොනකින් බලා යන්න",
    "හිත රිදුනද කියා දෙන්න ",
    "මතක අහුරු පොදි බදින්න ",
    "ඉඩක් තියෙනවද කියන්න ",
    "සදේ පා දුර ඇදෙන්න ",
    "දුක විතරක් ලියලා දෙන්න ",
    "මට තනිකම හුරු නැතිදා ",
    "නුඹට හිතේ දමා යන්න ",
    "නුඹට හිතේ දමා යන්න"
]

colors = [
    Fore.CYAN,
    Fore.MAGENTA,
    Fore.YELLOW,
    Fore.GREEN
]

def type_line(line, color, speed=0.2):
    for char in line:
        sys.stdout.write(color + char)
        sys.stdout.flush()
        time.sleep(speed)
    print(Style.RESET_ALL)

print(Fore.BLUE + "\n🎵 Playing lyrics...\n")
time.sleep(1)

for i in range(len(lyrics)):
    type_line(lyrics[i], colors[i % len(colors)])
    time.sleep(1.2)

print(Fore.RED + "\n✨ End ✨")

# stop music at the end
pygame.mixer.music.stop()
