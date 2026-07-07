

import threading


def primefun(num):
     
    pl=[]
    for  no in num:
            freq=0 
            for j in range(1,no+1):
                if no%j==0:
                    freq=freq+1        
            if freq==2:
                pl.append(no)
    print(pl,"prime numbers")                    
        
    


def nonprimefun(num):
    
    
    npl=[]
    for no in num:
            freq=0
            for j in range(1,no+1):
                if no%j==0:
                    freq=freq+1
            if freq!=2:
                npl.append(no)      
    print(npl,"nonmprme numbers")            

    
def main():


    times=int(input("enter how many numbers you want to add in list :"))

    numlist=[]

    for i in range(times):
        no=int(input("enter the number to add in list :"))
        numlist.append(no)
    print("___"*15)    
    print(numlist,"   given list")    
    print("___"*15)



    prime=threading.Thread(target=primefun,args=(numlist,))   
    nonprime=threading.Thread(target=nonprimefun,args=(numlist,)) 


    prime.start()      
    nonprime.start()


    prime.join()      
    nonprime.join() 
    
    print("exit from main")

if __name__=="__main__":
     main()