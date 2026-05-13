import time
import asyncio
async def taskrunning(task,t):
    print('processing',task,'wait',t,'sec....')
    await asyncio.sleep(t)
    print(task,'completed...')

t1=taskrunning('browsing',5)
t2=taskrunning('whatsapp',4)
t3=taskrunning('chatgpt',3)
t4=taskrunning('claude',2)
t5=taskrunning('openai',7)

async def gater():
    await asyncio.gather(t1,t2,t3,t4,t5)

start=time.time()
asyncio.run(gater())
print(time.time()-start)
