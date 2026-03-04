import os
import time
from main import read_file
from solver import AStarSolver

INPUT_FOLDER = "input"

if __name__ == "__main__":
    print(f"{'File':<15} | {'Size':<6} | {'Nodes':<10} | {'Time (s)':<10} | {'Memory (KB)':<12}")
    print("-" * 65)

    for file_name in os.listdir(INPUT_FOLDER):
        if file_name.endswith(".txt"):
            path = os.path.join(INPUT_FOLDER, file_name)
            board, cages, size = read_file(path)

            solver = AStarSolver(board, cages)
            result, duration, nodes, memory = solver.solve()

            status = "Success" if result else "Failed"
            mem_kb = round(memory / 1024, 2) if memory else 0
            dur_s = round(duration, 4) if duration else 0

            print(f"{file_name:<15} | {size:>1}x{size:<2} | {nodes:<10} | {dur_s:<10} | {mem_kb:<12}")