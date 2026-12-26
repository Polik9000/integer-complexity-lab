"""Run from lean/. Every named theorem in the audited source directory."""
from pathlib import Path
import re,subprocess
names=[]
for f in sorted(Path('IntegerComplexity/Atlas2').glob('*.lean')):
    src=re.sub(r'/-.*?-/','',f.read_text(),flags=re.S)
    assert 'namespace IntegerComplexity.Atlas' in src
    names+=re.findall(r'^(?:@\[.*?\]\s+)?(?:theorem|lemma)\s+([^\s:(]+)',src,re.M)
assert len(names)==len(set(names))
s='import IntegerComplexity\n'+''.join('#print axioms IntegerComplexity.Atlas.'+n+'\n' for n in names)
p=subprocess.run(['lake','env','lean','--stdin'],input=s,text=True,capture_output=True)
print(p.stdout,p.stderr)
assert not p.returncode
sets=re.findall(r'depends on axioms: \[(.*?)\]',p.stdout,re.S)
assert len(sets)+p.stdout.count('does not depend on any axioms')==len(names)
u={a.strip() for x in sets for a in x.split(',')}
assert u <= {'propext','Quot.sound','Classical.choice'}
print('TOTAL',len(names),sorted(u))
