import sys
import time
import random
import os
import psutil
import multiprocessing as mp

A_global = None
B_global = None

def init_matrix_zero(n):
    return [[0.0 for _ in range(n)] for _ in range(n)]

def set_matrix_zero(M):
    n = len(M)
    for i in range(n):
        for j in range(n):
            M[i][j] = 0.0

def rand_matrix(M):
    n = len(M)
    for i in range(n):
        for j in range(n):
            M[i][j] = random.random()

def init_worker(A, B):
    global A_global, B_global
    A_global = A
    B_global = B

def multiply_block(args):
    start, end = args
    n = len(A_global)
    C_block = [[0.0 for _ in range(n)] for _ in range(end - start)]

    for i in range(start, end):
        row_out = C_block[i - start]
        row_a = A_global[i]
        for j in range(n):
            s = 0.0
            for k in range(n):
                s += row_a[k] * B_global[k][j]
            row_out[j] = s

    return (start, C_block)

def mult_matrix_parallel(A, B, processes):
    n = len(A)
    block_size = n // processes
    multiply_ranges = []

    start = 0
    for p in range(processes):
        end = start + block_size
        if p == processes - 1:
            end = n
        multiply_ranges.append((start, end))
        start = end

    with mp.Pool(processes=processes, initializer=init_worker, initargs=(A, B)) as pool:
        results = pool.map(multiply_block, multiply_ranges)

    # build final matrix C
    C = init_matrix_zero(n)
    for (start, C_block) in results:
        for i in range(len(C_block)):
            C[start + i] = C_block[i]

    return C

def main():
    if len(sys.argv) < 4:
        print("Usage: python matrix_parallel.py <n> <runs> <processes>")
        sys.exit(1)

    n = int(sys.argv[1])
    runs = int(sys.argv[2])
    processes = int(sys.argv[3])

    process = psutil.Process(os.getpid())
    memory_start = process.memory_info().rss

    a = init_matrix_zero(n)
    b = init_matrix_zero(n)

    memory_stop = process.memory_info().rss
    memory_diff = (memory_stop - memory_start) / (1024 * 1024)

    total_time = 0
    
    for _ in range(runs):
        rand_matrix(a)
        rand_matrix(b)
        
        time_start = time.time()
        
        mult_matrix_parallel(a, b, processes)
        
        time_stop = time.time()
        total_time = total_time + (time_stop - time_start)


    print(f"PythonParallel: n={n}, runs={runs}, processes={processes}, "
          f"time={total_time:.3f}s, timePerRun={total_time/runs:.3f}s, "
          f"memoryUsed={memory_diff:.2f}MB")

if __name__ == "__main__":
    main()