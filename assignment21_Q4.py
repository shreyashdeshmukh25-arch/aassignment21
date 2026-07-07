

import threading
add=0
mult=1

def addlistno(num):
    global add
    for no in num:
        add=add+no
    

     
            

def multlistno(num):
    global mult
    for no in num:
        mult=mult*no
    
    
    

    
def main():
    

    times=int(input("enter how many numbers you want to add in list :"))

    numlist=[]

    for i in range(times):
        no=int(input("enter the number to add in list :"))
        numlist.append(no)
    print("___"*15)    
    print(numlist,"   given list")    
    print("___"*15)



    t1=threading.Thread(target=addlistno,args=(numlist,))   
    t2=threading.Thread(target=multlistno,args=(numlist,)) 


    t1.start()      
    t2.start()


    t1.join()      
    t2.join() 

    global add
    global mult
    print("sum of all elemente in list :",add)
    print("multiplication of all elemente in list :",mult)

    
    print("exit from main")

if __name__=="__main__":
     main()