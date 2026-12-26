"""Remaining blind spot in the parenthesis of R-0312. See tails5.txt."""
import mmap,sys
src=open(sys.argv[1],'rb')
C=mmap.mmap(src.fileno(),0,access=mmap.ACCESS_READ)
M=len(C)-1
covered=unknown=prior=0
for n in range(1,1+M//3**9):
    x=n
    while x<=M//3:
        if C[x]+3>C[3*x]:
            assert x < n*3**8
            prior+=1
            break
        x*=3
    else:
        if 3**(4*(C[n]-1))<n**12*3**19:covered+=1
        else:unknown+=1
print('n <=',M//3**9,'earlier',prior,'in range for alt5',covered,'out of range',unknown)
