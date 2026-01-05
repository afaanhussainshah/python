if __name__ == '__main__':
    
    lns=[]
    n=int(input("eneter n :"))
    for _ in range(n):
        name = input()
        score = float(input())
        lns.append([name,score])
       
       
    print(lns)   
    
    marks=[]
    for i in range(n):
        marks.append(lns[i][1])
        
    