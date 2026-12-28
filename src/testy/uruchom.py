"""Puszcza wszystkie testy po kolei: python3 src/testy/uruchom.py [fragment nazwy]"""
import glob, os, re, subprocess, sys
K = os.path.dirname(os.path.abspath(__file__)); zle = []
for f in sorted(glob.glob(K + '/t*.py')):
    n = os.path.basename(f)
    if len(sys.argv) > 1 and sys.argv[1] not in n: continue
    r = subprocess.run([sys.executable, '-B', f], capture_output=True, text=True); o = r.stdout
    b = [l for l in o.splitlines() if 'ŹLE' in l and 'ŹLE: 0' not in l or re.search(r'błędy:? \[[^\]]', l) or re.search(r'wylewa(?: się)? \[[^\]]', l)
         or re.search(r'rozjazdy [1-9]|niebezpieczne zamienniki [1-9]|wpisy te same: False|stara kopia: False|kod wykonany: [1-9]|wstrzyknięte img: [1-9]', l)]
    ok = not r.returncode and not b
    print('ok ' if ok else 'ŹLE', n)
    if not ok:
        zle.append(n); print('   ', '\n    '.join(b or r.stderr.strip().splitlines()[-3:]))
print('Wszystko przechodzi' if not zle else 'Nie przechodzi: ' + ', '.join(zle)); sys.exit(bool(zle))
