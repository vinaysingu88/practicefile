
from threading import Thread
import time
def order(menu,t):
    print(f'{menu} prepaing in {t} min')
    time.sleep(t)
    print(f'order completed...\nplease take your {menu} thank you...')

t1=order
t2=order
t3=order
t4=order

w1=Thread(target=t1,args=('chicken biryani',9))
w2=Thread(target=t2,args=('mutton biryani',11))
w3=Thread(target=t3,args=('paneer biryani',5))
w4=Thread(target=t4,args=('veg biryani',6))
start=time.time()
w1.start()
w2.start()
w3.start()
w4.start()

w1.join()
w2.join()
w3.join()
w4.join()
print(time.time()-start)