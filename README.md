README

Final Project
Algorithms and Data Structures (MSCS-532-M80) – Fall 2025
University of the Cumberlands, Kentucky
Authors: Sachin Karki, Satish Penmatsa


Project Overview

This Python program compares sequential and threaded implementations of the Quicksort algorithm.
It measures execution time and memory usage for different input sizes to observe performance differences.

Features
	•	Two Quicksort methods: simple and randomized
	•	Sequential and threaded performance comparison
	•	Tracks memory usage with psutil
	•	Displays time and memory bar charts using matplotlib

Requirements

Install the following Python libraries before running:

pip install psutil matplotlib numpy


How to Run

Run the program in the terminal:

python main.py

The program will:
	1.	Generate random data sets of different sizes.
	2.	Compare sequential and threaded sorting times.
	3.	Print performance differences.
	4.	Display charts for time and memory usage.

Sample Output

Size: 100000
Time Difference (Seq - Thr): 0.01089s (Sequential is Faster!)
Memory Difference (Thr - Seq): 3.69MB (Threaded is Higher!)

Summary

Sequential Quicksort runs slightly faster for large data sets because Python threads are limited by the Global Interpreter Lock (GIL).
Threaded execution uses more memory without significant time improvement.