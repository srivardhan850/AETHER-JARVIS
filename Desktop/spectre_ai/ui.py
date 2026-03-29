from colorama import Fore, Back, Style, init
init(autoreset=True)
from config import AI_NAME, VERSION
import time
import sys
import os

SPINNER = ['|', '/', '-', '\\']
status_spinner_index = 0

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def init_hud():
    clear_screen()
    print(f"{Fore.CYAN}{Style.BRIGHT}{'='*60}")
    print(f"{Back.BLACK}{Fore.CYAN}      {AI_NAME} AI HUD v{VERSION} - Iron Man Style Terminal      {Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")

def display(output):
    clear_screen()
    init_hud()
    print(f"{Fore.GREEN}{Style.BRIGHT}[{AI_NAME} OUTPUT]{Style.RESET_ALL}")
    print(f"{Fore.WHITE}{output}{Style.RESET_ALL}")
    print(f"{Fore.YELLOW}{'='*60}{Style.RESET_ALL}")

def update_status(msg):
    global status_spinner_index
    status_spinner_index = (status_spinner_index + 1) % len(SPINNER)
    spinner = SPINNER[status_spinner_index]
    clear_screen()
    init_hud()
    print(f"{Fore.YELLOW}{Style.BRIGHT}[STATUS] {spinner} {msg} {Style.RESET_ALL}")
    print(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}")
    sys.stdout.flush()
