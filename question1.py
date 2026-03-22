def findpartitions(s):
    res=[]

    def backtrack(start, path):
        if start==len(s):
            if len(path)>=3:
                res.append(path[:])
            return

        for end in range(start+1, len(s)+1):
            numstr=s[start:end]
            if len(numstr)>1 and numstr[0]=='0':
                continue

            num=int(numstr)
            if len(path)>=2:
                if num!=path[-1]+path[-2]:
                    continue

            path.append(num)
            backtrack(end,path)
            path.pop()

    backtrack(0, [])
    return res


s="1111213"
ans=findpartitions(s)

for partition in ans:
    print(' '.join(map(str,partition)))