"""Build S_K with the T0015 construction (build.Builder) and write it in Altman's text format."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'T0015-alg8-certificate'))
from build import Builder, Table
from ldp import fmt
K = int(sys.argv[1]); out = open(sys.argv[2], 'w')
b = Builder(Table()); b.run(K)
for p in b.S[K]: out.write('%s : %d\n' % (fmt(p[0]), p[1]))
