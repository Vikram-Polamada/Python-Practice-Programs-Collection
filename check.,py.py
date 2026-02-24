def check_prime(n):
    if n>1:
        for i in range(2,n):
            if n%i==0:
                return False
        return True
    return False
val = int(input('Enter max bound:'))
print('prime numbers upto',val)
for x in range(1,val+1):
    s = check_prime(x)
    if s==True:
        print(x)
