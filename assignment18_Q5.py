# addition of prime numbes from list

from marvellous import chkprimr


def listprime(nols):
    primesum=0
    
    for i in nols:
        ret=chkprimr(i)
        if ret==None:
              pass
        else:
            primesum=primesum+ret
    print(f"the sum of prime no. is: {primesum}")


def main():
    times=int(input(" enter how much element you want to add in list:"))
    nolist=[]
    for i in range(0,times):
            no=int(input(" enter a number to add  : "))
            nolist.append(no) 
    print(f"given list :{nolist}")           

    listprime(nolist)
   



if __name__=="__main__":
     main()