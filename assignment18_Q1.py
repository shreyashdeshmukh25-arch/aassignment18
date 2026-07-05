# program which takes no in list and give sum of all elements

import threading

def sumlist(nos):
    sum=0
    for i in nos:
        sum=sum+i
    print(f"addition of all elements are {sum}")    

def main():
    times=int(input(" enter how much element you want to add in list:"))
    nolist=[]
    for i in range(0,times):
        no=int(input(" enter a number to add  : "))
        nolist.append(no)

    t1=threading.Thread(target=sumlist,args=(nolist,))
    t1.start()
    t1.join()


if __name__=="__main__":
    main()            