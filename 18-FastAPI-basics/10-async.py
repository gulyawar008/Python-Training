import time
from fastapi import FastAPI, HTTPException, Request
import asyncio

app = FastAPI(title="Todo API")


@app.get("/")
def task1():
    print("Task 1 started")
    time.sleep(5)
    print("Task 1 completed")
    return {"message": "Task 1 completed"}

@app.get("/task4")
def task4():
    print("Task 4 started")
    time.sleep(3)
    print("Task 4 completed")
    return {"message": "Task 4 completed"}

@app.get("/task2")
async def task2():
    print("Task 2 started")
    await asyncio.sleep(5)
    print("Task 2 completed")
    return {"message": "Task 2 completed"}


@app.get("/task3")
async def task3():
    print("Task 3 started")
    await asyncio.sleep(5)
    print("Task 3 completed")
    return {"message": "Task 3 completed"}

@app.get("/task5")
async def task5():
    print("Task 5 started")
    time.sleep(3)
    print("Task 5 completed")
    return {"message": "Task 5 completed"}

@app.get("/users")
def get_users():

    print("Fetching users...")

    time.sleep(5)   # Blocking

    return {"users": ["Aman", "Rahul", "John"]}