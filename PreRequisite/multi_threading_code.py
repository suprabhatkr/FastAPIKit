
from threading import Thread
import time

class Hi(Thread):
    def greet(self):
        for i in range(5):
            print("Hi!")

    def run(self):
        for i in range(5):
            print("Hi (threaded)")
            time.sleep(0.1)

class Hello(Thread):
    def greet(self):
        for i in range(5):
            print("Hello!")

    def run(self):
        for i in range(5):
            print("Hello (threaded)")
            time.sleep(0.1)

def greet_hi():
    for i in range(5):
        print("Hi! (function)")
        time.sleep(0.1)

def greet_hello():
    for i in range(5):
        print("Hello! (function)")
        time.sleep(0.1)

def download_file(filename):
    print(f"Downloading {filename}")
    time.sleep(0.5)
    print(f"Downloaded {filename}")

if __name__ == "__main__":
    print("Without threading")

    without_threading_Hi = Hi()
    without_threading_Hello = Hello()
    without_threading_Hi.greet()
    without_threading_Hello.greet()

    print("With threading")

    with_threading_Hi = Hi()
    with_threading_Hello = Hello()
    with_threading_Hi.start()
    with_threading_Hello.start()
    
    with_threading_Hi.join()
    with_threading_Hello.join()
    
    print("Class Threading complete")

    threading_function_Hi = Thread(target=greet_hi)
    threading_function_Hello = Thread(target=greet_hello)
    threading_function_Hi.start()
    threading_function_Hello.start()

    threading_function_Hi.join()
    threading_function_Hello.join()

    print("Function Threading complete")

    files = ["file1.txt", "file2.txt", "file3.txt"]
    print("Downloading file without threading")

    start_time = time.time()
    for file in files:
        download_file(file)
    end_time = time.time()
    print(f"Serialized Download time: {round(end_time - start_time, 2)} seconds")

    print("Downloading file with threading")

    start_time = time.time()
    threads = []
    for file in files:
        threads.append(Thread(target=download_file, args = (file,)))
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    end_time = time.time()
    print(f"Parallel Download time: {round(end_time - start_time, 2)} seconds")
