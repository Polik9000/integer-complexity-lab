"""Generate a separate trial of the *same* two proofs under the correct domain.
Execute in lean/. Does not modify any original file."""
from pathlib import Path
src=Path('IntegerComplexity/Atlas2/Reduction.lean').read_text()
definition=src[src.index('def L1StarAt'):src.index('/-! ### T0025 Lemma 1')]
assert definition.count('(l : Nat), Asc')==1
definition=definition.replace('(l : Nat), Asc','(l : Nat), 3 ≤ l → Asc')
proof=src[src.index('theorem l1star_count '):]
assert proof.count('hL es l hA')==1
proof=proof.replace('hL es l hA','hL es l (by omega) hA')
print('import IntegerComplexity\nnamespace IntegerComplexity.Atlas')
print((definition+proof).replace('L1StarAt','DomainMargin').replace('l1star_count','domain_count').replace('l1star_power','domain_power'))
print('#print axioms IntegerComplexity.Atlas.domain_count\n#print axioms IntegerComplexity.Atlas.domain_power')
