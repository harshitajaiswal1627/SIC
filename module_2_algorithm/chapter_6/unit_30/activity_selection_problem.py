def activity_selection(start,finish):
    meetings=[]
    i=0
    meetings.append(i)
    for j in range(1,len(start)):
        if finish[i]<=start[j]:
            meetings.append(j)
            i=j
    return meetings
start=[1,3,2,0,5,8,5]
finish=[2,4,5,6,6,9,9]
meetings=activity_selection(start,finish)
maximum=len(meetings)
print(meetings,maximum)