import random 
colours=["voilet","indigo","blue","green","yellow","orange","red"]

end= random.randrange(0,2)+3
begin= random.randrange(end)+1
for i in range(begin,end):
    print(colours[i],end=" and ")

