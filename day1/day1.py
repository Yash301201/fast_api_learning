'''
Synschronous Execution and Asynschronous
Sync--> Function waits for an operation to finish

Asynschronous: can suspend while waiting for an awaitable operation


import time 
def task(name):
    time.sleep(2)
    print(name,'Completed')
task("Order for Yash:")
task("Order for Yashu: ")
'''
#concurrent mechanism
# import asyncio
# async def task(name):
#     await asyncio.sleep(2)
#     print(name,"Completed")
# async def main():
#     await asyncio.gather(task("Order: A"),
#                          task("Order: B"),
#                          task("Order: C"),
#                          task("Order: D"),
#                          task("Order: E"),
#                          )
# asyncio.run(main())

#Use async def with non-blocking, awaiting libraries.. -->FASTAPI
#FASTAPI runs ordinary route functions, in a thread pool..
#Pydantic--> python data validation and serialization library 

from fastapi import FastAPI
#create an object
app = FastAPI(title = "Welcome")
@app.get('/')
def home():
    return {"messaga":"Welcome to the journey of fastapi",
            "batch":"PFS-VSP-006",
            "name":['Yash','Siva']}
