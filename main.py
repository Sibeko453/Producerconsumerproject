import os
import threading
from buffer import Buffer
from producer import Producer
from consumer import Consumer

def main():
    data_dir = "data"
    os.makedirs(data_dir, exist_ok=True)

    shared_buffer = Buffer(max_size=10)
    producer = Producer(shared_buffer, data_dir)
    consumer = Consumer(shared_buffer, data_dir)

    producer_thread = threading.Thread(target=producer.run)
    consumer_thread = threading.Thread(target=consumer.run)

    producer_thread.start()
    consumer_thread.start()

    producer_thread.join()
    consumer_thread.join()

if __name__ == "__main__":
    main()
