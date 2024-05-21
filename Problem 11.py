# 11. Write a programme to take input mobile pin from user the length of pin must be six numbers
# or characters if user enter correct pin then display "mobile is unlocked" and if user enter incorrect
# pin three times then user need to wait for 30 seconds for the next try.

import threading
import time

def getpin():
    i = 2
    while i >= 0:
        i -= 1
        try:
            pin = int(input("Enter 6 digit pin: "))
            if 100000 <= pin <= 999999:
                if pin == 123456:
                    print("mobile is unlock")
                    return 10
                else:
                    print(f"wrong password ! your chances remaining {i+1}")
            else:
                print(f"wrong password ! your chances remaining {i+1}")

        except:
            print("Don't enter any string or special characters.")

    return i

def locked(i):
    if i <= 0:
        print("your mobile is locked for 30 sec")
        t1 = threading.Thread()
        t1.start()
        i = 30
        while i >= 0:
            print("\r", i, end="")
            time.sleep(1)
            i -= 1
        print()
        getpin()

    else:
        return None

if __name__ == "__main__":
    a = getpin()
    locked(a)