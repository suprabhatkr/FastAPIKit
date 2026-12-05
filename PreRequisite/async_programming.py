import asyncio

# Define a coroutine that simulates a time consuming task
async def fetch_data(delay, id):
    print(f"Fetching data {id} ...")
    if delay > 2:
        raise ValueError("Delay should be less than 2 seconds")
    await asyncio.sleep(delay)
    print(f"Data {id} fetched")
    return f"Data {id}"

# Find the sequence of coroutine execution
async def execution_sequence():
    task1 = fetch_data(2, 1)
    task2 = fetch_data(1, 2)
    print("Task 1 started") # this will be executed before fetch data, as coroutines, doesn't get executed till they are
                            # awaited
    await task1
    print("Task 1 finished")
    print("Task 2 started")
    await task2
    print("Task 2 finished")

# using tasks, peroforming operation parallely
async def parallel_execution():
    print("Parallel execution started")
    task1 = asyncio.create_task(fetch_data(2, 1)) # asyncio.create_task take coroutine object and can run them
    task2 = asyncio.create_task(fetch_data(1, 2)) # parallely
    await asyncio.gather(task1, task2)

async def task_group_execution(): # task gather doesn't support error handling, so we use task group
    print("Task group execution started")
    tasks = []
    async with asyncio.TaskGroup() as tg:
        for sleep_time, task_id in [(2, 1), (1, 2)]:
            task = tg.create_task(fetch_data(sleep_time, task_id))
            tasks.append(task)

    results = [task.result() for task in tasks]

    print(results)

async def some_async_function(future):
    print("Some async function started")
    await asyncio.sleep(2)
    future.set_result("Some result")
    print("Some async function finished")

async def future_based_execution():
    print("Future based execution started")
    await asyncio.gather(*[fetch_data(2, 1), fetch_data(1, 2)])
    loop = asyncio.get_running_loop()
    future = loop.create_future()
    asyncio.create_task(some_async_function(future))
    print(await future)

lock = asyncio.Lock() # as lock gets acquired, only one coroutine can execute at a time
shared_resource = 0

async def lock_based_execution():
    global shared_resource
    async with lock:
        shared_resource += 1
        print(shared_resource)
        await asyncio.sleep(2)

semaphore = asyncio.Semaphore(2)  # as the count is 2, only 2 coroutines can execute at a time
async def semaphore_based_execution():
    global shared_resource
    print("shared resource value before increment:", shared_resource)
    async with semaphore:
        shared_resource += 1
        print(shared_resource)
        await asyncio.sleep(2)
        print("shared resource value after increment:", shared_resource)

# coroutine function
async def main():
    #await execution_sequence()
    #await parallel_execution()
    await future_based_execution()
    await task_group_execution()
    await asyncio.gather(*(lock_based_execution() for _ in range(5)))
    await asyncio.gather(*(semaphore_based_execution() for _ in range(5)))



if __name__ == "__main__":
    asyncio.run(main())