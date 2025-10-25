"""
    Final Project
    Sachin Karki
    Satish Penmatsa
    2025 Fall - Algorithms and Data Structures (MSCS-532-M80) - Full Term
    University of the Cumberland – Kentucky
"""

import time
import random
import threading
import psutil
import matplotlib.pyplot as plt
import numpy as np


class Algorithms:
    def quicksort_simple(self, array):
        if len(array) <= 1:
            return array
        pivot = array[len(array) // 2]
        left = [x for x in array if x < pivot]
        middle = [x for x in array if x == pivot]
        right = [x for x in array if x > pivot]
        return self.quicksort_simple(left) + middle + self.quicksort_simple(right)

    def quicksort_randomized(self, array):
        if len(array) <= 1:
            return array
        pivot = random.choice(array)
        left = [x for x in array if x < pivot]
        middle = [x for x in array if x == pivot]
        right = [x for x in array if x > pivot]
        return self.quicksort_randomized(left) + middle + self.quicksort_randomized(right)


def get_memory_usage():
    if psutil is not None:
        try:
            rss_bytes = psutil.Process().memory_info().rss
            return rss_bytes / (1024 * 1024)  # Convert to MB
        except Exception as e:
            print("Exception in Memory", e)
    return None


def test(data):
    run = Algorithms()
    start_time = time.time()
    run.quicksort_simple(data[:])
    run.quicksort_randomized(data[:])
    end_time = time.time()
    memory = get_memory_usage()
    return end_time - start_time, memory


def test_threaded(data):
    run = Algorithms()

    def run_simple(result_dict):
        result_dict['simple'] = run.quicksort_simple(data[:])

    def run_randomized(result_dict):
        result_dict['randomized'] = run.quicksort_randomized(data[:])

    result_dict = {}
    thread1 = threading.Thread(target=run_simple, args=(result_dict,))
    thread2 = threading.Thread(target=run_randomized, args=(result_dict,))

    start_time = time.time()
    thread1.start()
    thread2.start()
    thread1.join()
    thread2.join()
    end_time = time.time()

    memory = get_memory_usage()
    return end_time - start_time, memory


def compare_tests():
    sizes = [100000, 500000, 1000000]
    size_labels = ['100k', '500k', '1M']  # Human-readable labels for input sizes
    seq_times = []
    thr_times = []
    seq_memories = []
    thr_memories = []

    for i in sizes:
        random.seed(42)
        data = [random.randint(0, 100000) for _ in range(i)]

        # Run sequential test
        seq_time, seq_memory = test(data)
        seq_times.append(seq_time)
        seq_memories.append(seq_memory)

        # Run threaded test
        thr_time, thr_memory = test_threaded(data)
        thr_times.append(thr_time)
        thr_memories.append(thr_memory)

        # Calculate differences
        time_diff = seq_time - thr_time
        memory_diff = thr_memory - seq_memory

        print(f"\nSize: {i}")
        print(f"Time Difference (Seq - Thr): {abs(time_diff):.5f}s "
              f"({'Sequential' if abs(time_diff) > 0 else 'Threaded'} is Faster!)")
        print(f"Memory Difference (Thr - Seq): {memory_diff:.2f}MB "
              f"({'Threaded' if memory_diff > 0 else 'Sequential'} is Higher!)")

    # Histogram: Time distribution
    plt.figure(figsize=(8, 6))  # Adjusted size for individual plot
    width = 0.35  # Bar width
    x = np.arange(len(size_labels))
    plt.bar(x - width/2, seq_times, width, label='Sequential', color='blue', alpha=0.5)
    plt.bar(x + width/2, thr_times, width, label='Threaded', color='red', alpha=0.5)
    plt.title('Time Distribution')
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.xticks(x, size_labels)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

    # Histogram: Memory distribution
    plt.figure(figsize=(8, 6))  # Adjusted size for individual plot
    plt.bar(x - width/2, seq_memories, width, label='Sequential', color='blue', alpha=0.5)
    plt.bar(x + width/2, thr_memories, width, label='Threaded', color='red', alpha=0.5)
    plt.title('Memory Distribution')
    plt.xlabel('Input Size')
    plt.ylabel('Memory (MB)')
    plt.xticks(x, size_labels)
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    compare_tests()