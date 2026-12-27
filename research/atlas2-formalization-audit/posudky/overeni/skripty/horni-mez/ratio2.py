import math
def P(D): return (D+2)**2*(14.5+2.53*math.log2(D+2))
def T1(D): return P(D)*(2**D+10.1*D)+15.7*D
def new(D): return 4096*(D+2)**2*2**D
for D in [0,9,12,30,100]: print("pr32 sample D=%d ratio %.1f"%(D,new(D)/T1(D)))
# T0031 Dusledek 3 approx V_W ~ 9.33 D 2^D P(D)
for D in range(14,22): print("D=%d new/V_W approx %.3f"%(D,new(D)/(9.33*D*2**D*P(D))))
