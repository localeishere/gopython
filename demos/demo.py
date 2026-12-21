import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import gopython as gp

def main():
    gp.run('demo.go',['this is a positional argument #1','this is a positional argument #2'])

if __name__ == "__main__":
    main()