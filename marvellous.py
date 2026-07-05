 #  functions


def chkprimr(num):
    times=0
    for i in range(1,num+1):
        if num%i==0:
            times=times+1
    if times==2:
        return num      



