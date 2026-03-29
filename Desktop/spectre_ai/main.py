from voice import speak, wait_for_wake, listen
from brain import process_command
from executor import execute
from ui import init_hud, display, update_status
from config import AI_NAME

def main():
    speak(f"{AI_NAME} Advanced System v2.0 Activated")
    init_hud()
    update_status("SYSTEM BOOT COMPLETE - Voice Active")

    while True:
        wait_for_wake()
        cmd = listen()
        
        if not cmd:
            continue

        system_cmd = process_command(cmd)

        if system_cmd == "exit":
            update_status("SHUTDOWN INITIATED")
            speak("Shutting down AI system")
            break

        if system_cmd:
            update_status(f"EXECUTING: {cmd.upper()}")
            speak("Executing command")
            output = execute(system_cmd)
            display(output)
            update_status("COMMAND COMPLETE - IDLE")
        else:
            speak("Command not recognized. Try 'my ip', 'scan my network', 'show processes', 'exit'")
            update_status("UNKNOWN COMMAND")

if __name__ == "__main__":
    main()
