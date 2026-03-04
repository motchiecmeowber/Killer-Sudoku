import pygame
import os
from main import read_file
from solver import AStarSolver
from visualizer import Visualizer

if __name__ == "__main__":
    pygame.init()

    input_file = os.path.join("input", "easy.txt")
    board, cages, size = read_file(input_file)

    vis = Visualizer(size=size, window_width=600)
    solver = AStarSolver(board, cages)

    solve_gen = solver.solve_visualize()

    running = True
    solving = False
    is_paused = False
    speed = 250
    current_board = board
    last_move = None
    start_time = 0

    while running:
        vis.draw_grid(current_board, last_move)
        vis.draw_cages(cages)
        vis.draw_info(solver.nodes_expanded, speed, is_paused)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    solving = True
                if event.key == pygame.K_p: #press P to pause
                    is_paused = not is_paused
                if event.key == pygame.K_UP:
                    speed = max(10, speed - 10)
                if event.key == pygame.K_DOWN:
                    speed += 10
                if event.key == pygame.K_ESCAPE:
                    running = False

        if solving and not is_paused:
            try:
                step_res = next(solve_gen)
                current_board, finished, highlight = step_res

                vis.draw_grid(current_board, highlight)
                vis.draw_cages(cages)
                pygame.display.flip()
                pygame.time.delay(int(speed * 0.7))

                vis.draw_grid(current_board)
                vis.draw_cages(cages)
                pygame.display.flip()
                pygame.time.delay(int(speed * 0.3))

                if finished:
                    solving = True
            except StopIteration:
                solving = False
        
        pygame.display.flip()
    pygame.quit()