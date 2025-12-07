from threading import Semaphore, Lock
class Buffer:
    def __init__(self, max_size=10):
        self.buffer = []
        self.max_size = max_size
        self.mutex = Lock()
        self.empty = Semaphore(max_size)
        self.full = Semaphore(0)

    def insert(self, item):
        self.empty.acquire()
        self.mutex.acquire()
        self.buffer.append(item)
        print(f"[BUFFER] Inserted {item}. Current buffer: {self.buffer}")
        self.mutex.release()
        self.full.release()

    def remove(self):
        self.full.acquire()
        self.mutex.acquire()
        item = self.buffer.pop(0)
        print(f"[BUFFER] Removed {item}. Current buffer: {self.buffer}")
        self.mutex.release()
        self.empty.release()
        return item
