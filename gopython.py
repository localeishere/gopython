import subprocess
from pathlib import Path
import shutil

# Check for go on system
try:
    version = subprocess.run(['go','version'],capture_output=True)
except FileNotFoundError:
    raise FileNotFoundError('[GoPython] Go was not found on your system. It can be installed at https://go.dev/')

class GoError(Exception):
    def __init__(self, message: str, go_type: str | None = None):
        super().__init__(message)
        self.go_type = go_type
keep_cache = False
built = [False,None]

def build(file):
    Path('.gopycache').mkdir(exist_ok=True)
    if not Path(file).is_file():
        raise FileNotFoundError('[GoPython] The file passed was not found. File passed: ' + str(file))
    result = subprocess.run(['go','build','-o','.gopycache',file],capture_output=True)
    stderr = result.stderr
    if stderr:
        raise GoError(f'Got stderr from go build with length more than zero ({len(stderr)}).\nError: {stderr}')
    built[0] = True
    built[1] = file

def run(file,args: list):
    if not Path(file).is_file() or not (Path('.gopycache/') / Path(file).name):
        raise FileNotFoundError('[GoPython] The file passed was not found. File passed: ' + str(file))
    if built[0]:
        print('r')
        result = subprocess.run([(Path('.gopycache/') / Path(built[1]).stem).resolve(),*(args or [])])
        stderr = result.stderr
        if stderr:
            raise GoError(f'Got stderr from go build with length more than zero ({len(stderr)}).\nError: {stderr}')
    else:
        result = subprocess.run(['go','run',file,*(args or [])])
        stderr = result.stderr
        if stderr:
            raise GoError(f'Got stderr from go build with length more than zero ({len(stderr)}).\nError: {stderr}')
    if not keep_cache:
        if Path('.gopycache').is_dir():
            shutil.rmtree('.gopycache')