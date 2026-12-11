import subprocess
def list_workspace() -> int:
    print('Listing workspace files...')
    res = subprocess.run(['ls', '-la'], shell=False, check=False)
    return res.returncode
