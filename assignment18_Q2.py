# program which takes no in list and give max ele

import threading

def ret_max(nos):
    nos.sort()
    print(f"the maximum number in list :{nos.pop()}")
  

def main():
    times=int(input(" enter how much element you want to add in list:"))
    nolist=[]
    for i in range(0,times):
        no=int(input(" enter a number to add  : "))
        nolist.append(no)

    t1=threading.Thread(target=ret_max,args=(nolist,))
    t1.start()
    t1.join()


if __name__=="__main__":
    main()            