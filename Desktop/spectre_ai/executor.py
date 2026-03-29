import subprocess

def execute(command):
    """
    Execute command with real-time streaming output.
    Returns full output as string.
    """
    try:
        process = subprocess.Popen(
            command, 
            shell=True, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.STDOUT, 
            text=True, 
            bufsize=1, 
            universal_newlines=True
        )
        output_lines = []
        for line in iter(process.stdout.readline, ''):
            line = line.rstrip()
            if line:
                output_lines.append(line)
                print(line)  # Console fallback/live
        
        process.wait()
        process.stdout.close()
        return '\n'.join(output_lines)
    except Exception as e:
        return f"Execution error: {str(e)}"
