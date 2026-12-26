exec(open('obstr2.py').read().split("found=[]")[0].replace("LEN=int(sys.argv[1])","LEN=0"))
m=24;E=(81**m-1)//80;a=999*E+11
print(family(a)[0], len(family(a)[1]), family(a)[1][-1])
print(family(3**5+11), family(3**5+3**3+11), family(3**5+3**2+11), family(3**5+12))
# relaxed check: count how many (N,j) give integer a of any form, LEN=12
cnt=0
for y in range(1,5):
    for t in range(3,13//y+1):
        Rt=(3**(t*y)-1)//(3**y-1)
        for B in range(1,3**y):
            N=B*Rt
            M3=3*N-1
            for j in range(0,12):
                if M3%(3**(j+1)+1)==0: cnt+=1
print("relaxed integer solutions",cnt)
