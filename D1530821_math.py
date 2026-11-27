def isPrime(k) -> bool: #判斷質數
    flag=True
    if k>1:
        for i in range(2,k):
            if k%i==0:
                flag=False
                break
    return flag

def tArea(n, h) -> float: #三角形
    a = n * h / 2
    return a

def ed(x1, y1, x2, y2) -> float: #歐幾里得距離/兩點距離
    return (((x2-x1)**2 + (y2-y1)**2))**0.5


def isPrime2(b) -> bool:
    if b < 2:
        return False

    for i in range(2, b):
        if b % i == 0:
            return False
    return True

if __name__ == "__main__": #重要=執行主要檔案程式
    print(tArea(3,4))
    print(ed(2,1,7,3))
    print(f"isPrime={isPrime(17)}")
    b = int(input('Please input b: '))
    for t in range(2, b+1):
        if isPrime2(t):
            print(t, end=' ')

