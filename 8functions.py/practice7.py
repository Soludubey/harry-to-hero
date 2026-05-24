def rem(l, word):
    for item in l:
        
        l.remove(word)
        return l
    
l =["Solu","Harry","Kartik","an"]
print(rem(l,"an"))

