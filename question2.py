coord=[[20,10],[10,20],[20,20],[10,10]]
valarr=[]
for i in range(4):
    for j in range(4):
        if i!=j:
            dist=(((coord[j][0]-coord[i][0])**2)+((coord[j][1]-coord[i][1])**2))
            valarr.append(dist)
sortedvalarr=sorted(valarr)
sidearr=set(sortedvalarr[:8])
diagarr=set(sortedvalarr[8:])
if len(sidearr)==1 and len(diagarr)==1:
    print("YES")
else:
    print("NO")