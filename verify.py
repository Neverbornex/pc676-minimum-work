# SPDX-License-Identifier: Apache-2.0
"""Run from the extracted folder with python verify.py. Standard library only.
Checks the manifest, regenerates calculation outputs in a fresh temporary folder
and cross-checks the saved data. The PDF build is separate and optional.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
import hashlib, csv, json, subprocess, sys, os

root=Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Assertions must be enabled")


def run(name,*params):
    result=subprocess.run([sys.executable,str(root/name),*map(str,params)],cwd=root,
               capture_output=True, encoding='utf-8', env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','PYTHONUTF8':'1'})
    if result.returncode:
        raise RuntimeError(result.stdout+'\n'+result.stderr)
    print(name, result.stdout.strip().splitlines()[-1])
    return result.stdout.splitlines()


def csv_read(p):
    with p.open(encoding='utf8',newline='') as f:
        return list(csv.reader(f))


def main():
    records=(root/'SHA256SUMS.txt').read_text('utf8').splitlines()
    for line in records:
        digest,filename=line.split('  ',1)
        path=(root/filename).resolve()
        assert path.is_relative_to(root) and path.is_file()
        assert hashlib.sha256(path.read_bytes()).hexdigest()==digest,filename
    print(len(records),'files verified against local manifest')
    with TemporaryDirectory() as td:
        temp=Path(td)
        run('check_results.py','--csv',temp/'uniform.csv')
        assert csv_read(temp/'uniform.csv')==csv_read(root/'uniform_bounds.csv')
        run('check_matching.py')
        run('enclose_optimum.py','--json',temp/'optimum.json')
        assert json.loads((temp/'optimum.json').read_text('utf8'))==json.loads((root/'optimum.json').read_text('utf8'))
        run('direct_check.py','--csv',temp/'protocol.csv')
        p=csv_read(temp/'protocol.csv')
        assert p==csv_read(root/'protocol.csv') and len(p)==1026
        rows=[[float(t) for t in row] for row in p[1:]]
        assert rows[0][:2]==[0.,0.] and rows[-1][:2]==[1.,1.]
        assert all(x[0]<y[0] and x[1]<y[1] for x,y in zip(rows,rows[1:]))
        assert all(.85<v<1.22 for a,b,v in rows)
        assert all(abs(q[1]+s[1]-1)<3e-12 for q,s in zip(rows,rows[::-1]))
    print("PASS. Data files regenerated. No mathematical proof has been checked by a proof assistant.")


if __name__=='__main__':
    main()
