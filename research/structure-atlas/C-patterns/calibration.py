import json
from common import DISC
from dense import load
from panel import panel
from affine import restricted_costs

c, roots, _ = load(DISC)
f = [bool(a)+2*bool(m)+4*(1 in a)+8*(a==[1] and not m) for a,m in roots]
print(json.dumps(panel(c,f,2,DISC,restricted_costs(DISC)),sort_keys=True,indent=1))
