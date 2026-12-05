import time
from threading import Thread
from multiprocessing import Process

def sum_of_squares(start, end):
    total = 0
    for i in range(start, end):
        total += i * i
    return total

if __name__ == "__main__":
    large_number = 1000000000
    print("sequential")
    start = time.time()
    print(sum_of_squares(1, large_number))
    end = time.time()
    print(f"sequential time: {round(end - start, 2)} seconds")
    print("parallel using thread")
    t1 = Thread(target=sum_of_squares, args=(0, large_number // 2))
    t2 = Thread(target=sum_of_squares, args=(large_number // 2, large_number))
    start = time.time()
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    end = time.time()
    print(f"parallel time using thread: {round(end - start, 2)} seconds")

    print("parallel using process")
    p1 = Process(target=sum_of_squares, args=(0, large_number // 2))
    p2 = Process(target=sum_of_squares, args=(large_number // 2, large_number))
    start = time.time()
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    end = time.time()
    print(f"parallel time using process: {round(end - start, 2)} seconds")
