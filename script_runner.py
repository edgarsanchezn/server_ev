import subprocess

class ScriptRunner:
    """Class to run terminal scripts like 'ping'."""
    @staticmethod
    def run_command(command):
        try:
            result = subprocess.run(
                command, shell=True, capture_output=True, text=True, timeout=10
            )
            return result.stdout if result.returncode == 0 else result.stderr
        except Exception as e:
            return str(e)
