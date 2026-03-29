import socket
import ipaddress
import platform
from config import *

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except:
        return "127.0.0.1"

def get_local_subnet(ip):
    try:
        net = ipaddress.ip_network(f"{ip}/24", strict=False)
        return str(net)
    except:
        return "192.168.1.0/24"

def extract_ip(cmd):
    words = cmd.split()
    for word in words:
        if "." in word and len(word.split('.')) == 4:
            return word
    return "127.0.0.1"

def process_command(cmd):
    cmd = cmd.strip()
    
    if "exit" in cmd:
        return "exit"
    
    elif "version" in cmd or "status" in cmd:
        return f"echo '{AI_NAME} v{VERSION} Active'"
    
    elif "my ip" in cmd:
        ip = get_local_ip()
        return f"echo 'Local IP: {ip}'"
    
    elif "scan my network" in cmd or "scan network" in cmd:
        subnet = get_local_subnet(get_local_ip())
        return f"nmap -sP {subnet}"
    
    elif "scan" in cmd:
        target = extract_ip(cmd)
        return f"nmap -sV {target}"
    
    elif "open metasploit" in cmd or "msf" in cmd:
        return "msfconsole"
    
    elif "who am i" in cmd:
        return "whoami"
    
    elif "show processes" in cmd or "processes" in cmd:
        if platform.system() == "Windows":
            return "tasklist /v"
        else:
            return "ps aux"
    
    elif "brute lab" in cmd or "hydra" in cmd:
        target = extract_ip(cmd)
        return f"echo 'Lab demo - Hydra would brute: hydra -l admin -P rockyou.txt {target} http-post-form'"
    
    return None
