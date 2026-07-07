

import threading

lock=threading.Lock()
shared_variable=0

def increment(num2):
      global shared_variable
      for i in range(num2):
        with lock:
              shared_variable+=1       
      
          
    
def main():
    global shared_variable
    
    shared_variable=int(input("enter the number to incerment :"))
    inc=int(input("enter how much times you want to incremeent : "))

    



    t1=threading.Thread(target=increment,args=(inc,))   
    t2=threading.Thread(target=increment,args=(inc,)) 
    t3=threading.Thread(target=increment,args=(inc,)) 
    t4=threading.Thread(target=increment,args=(inc,)) 
    t5=threading.Thread(target=increment,args=(inc,)) 
    
    t1.start()
    t2.start()
    t3.start()
    t4.start()
    t5.start()
     
    t1.join()
    t2.join()
    t3.join()
    t4.join()
    t5.join()


    print("final answer :-",shared_variable)
    

    
    print("exit from main")

if __name__=="__main__":
     main()