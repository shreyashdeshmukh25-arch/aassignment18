# program which takes no in list and give min ele

import threading

def freq(nos,chno):
    freq=0
    for i in nos:
        if chno==i:
            freq=freq+1

    print(f"frequncy  of {chno} is : {freq}")    
    
  

def main():
    times=int(input(" enter how much element you want to add in list:"))
    nolist=[]
    for i in range(0,times):
        no=int(input(" enter a number to add  : "))
        nolist.append(no)
    chkno=int(input("enter the number which you want ot ckeck :"))    

    t1=threading.Thread(target=freq,args=(nolist,chkno))
    t1.start()
    t1.join()


if __name__=="__main__":
    main()            