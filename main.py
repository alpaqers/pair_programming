
import random
import os
import time

TABLE_WIDTH = 20
TABLE_HEIGHT = 20
NUMBER_OF_ITERATIONS = 60
SLEEP_TIME = 0.5


def table_init(width, height):
    return [[random.choice(['. ', 'o ']) for _ in range(width)] for _ in range(height)]

def living_neighbors(table, x, y):
    neighbors = 0
    for i in range(-1, 2):
        for j in range(-1, 2):
            if (i == 0 and j == 0):
                continue
            if (0 <= x + i < len(table)) and (0 <= y + j < len(table[0])):
                if table[x + i][y + j] == 'o ':
                    neighbors += 1
    return neighbors

def update_table(table):
    new_table = [row[:] for row in table]
    for x in range(len(table)):
        for y in range(len(table[0])):
            neighbours = living_neighbors(table, x, y)
            if neighbours == 3:
                new_table[x][y] = 'o '
            elif neighbours < 2 or neighbours > 3:
                new_table[x][y] = '. '
            elif neighbours == 2:
                new_table[x][y] = table[x][y]
            
    return new_table

def render_table(table, i):
    strings = [''.join(row) for row in table]
    strings = '\n'.join(strings)
    ile_o = sum(row.count('o ') for row in table)
    ile_martwych = sum(row.count('. ') for row in table)
    print(f'Alive: {ile_o} | Dead: {ile_martwych} | Iteration: {i}')
    return strings

def main():
    table = table_init(TABLE_WIDTH, TABLE_HEIGHT)
    for i in range(NUMBER_OF_ITERATIONS):
        print(render_table(table, i))
        time.sleep(SLEEP_TIME)
        os.system('cls')
        table = update_table(table)



if __name__ == '__main__':
    main()