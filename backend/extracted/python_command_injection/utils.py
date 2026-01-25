
import subprocess

def run_command(cmd):
    # VULNERABILITY: Command Injection
    result = subprocess.call(cmd, shell=True)
    return result

# Example exploitation:
# run_command("ls; rm -rf /")
