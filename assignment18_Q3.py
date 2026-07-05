# program which takes no in list and give min ele

import threading

def ret_min(nos):
    nos.sort()
    print(f"the minimum number in list :{nos.pop(0)}")
  

def main():
    times=int(input(" enter how much element you want to add in list:"))
    nolist=[]
    for i in range(0,times):
        no=int(input(" enter a number to add  : "))
        nolist.append(no)

    t1=threading.Thread(target=ret_min,args=(nolist,))
    t1.start()
    t1.join()


if __name__=="__main__":
    main()            