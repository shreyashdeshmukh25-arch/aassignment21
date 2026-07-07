

import threading


def dis_max(num):
    num.sort()
    print("maximum element in list is  :",num[-1])
     
            

def dis_min(num):
    num.sort()
    print("minimum element in list is  :",num[0])
    

    
def main():


    times=int(input("enter how many numbers you want to add in list :"))

    numlist=[]

    for i in range(times):
        no=int(input("enter the number to add in list :"))
        numlist.append(no)
    print("___"*15)    
    print(numlist,"   given list")    
    print("___"*15)



    prime=threading.Thread(target=dis_max,args=(numlist,))   
    nonprime=threading.Thread(target=dis_min,args=(numlist,)) 


    prime.start()      
    nonprime.start()


    prime.join()      
    nonprime.join() 
    
    print("exit from main")

if __name__=="__main__":
     main()