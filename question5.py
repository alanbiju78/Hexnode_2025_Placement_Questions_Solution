seq=input()
seqlen=len(seq)

for i in range(0,seqlen):
    if seq[i]=='x':
        startx=i
        break
for i in range(seqlen-1,0,-1):
    if seq[i]=='x':
        endx=i
        break
hop=0
newseq=seq[startx:endx+1:]
newseqlen=len(newseq)
mid=newseqlen//2
newmid=mid
latemid=mid
for j in range(0,newseqlen):
    if j <=mid:
        if newseq[j]=='x':
            hop+=newmid-j-1
            newmid-=1
    else:
        if newseq[j]=='x':
            hop+=j-latemid-1
            latemid+=1

