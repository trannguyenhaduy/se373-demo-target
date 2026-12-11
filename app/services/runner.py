import subprocess
def run_cmd(user_cmd: str):
    return subprocess.run(user_cmd, shell=True, check=True)
    # end
