from pathlib import Path
import subprocess,sys
root=Path(__file__).resolve().parent
for script in ['run.py','verify.py','Shop/run.py','check_shop.py']:
    subprocess.run([sys.executable,str(root/script)],cwd=root,check=True)
