def main():
    with open("2025/4/input.txt", "r") as file:
        lines = file.readlines()
        grid = [[char for char in line.strip()] for line in lines]

        total_removed = 0
        removed_this_round = True

        while removed_this_round:
            removed_this_round = False
            to_remove = []

            for x in range(len(grid)):
                for y in range(len(grid[x])):
                    if grid[x][y] == "@" and count_neighbours(x, y, grid) < 4:
                        to_remove.append((x, y))

            for x, y in to_remove:
                grid[x][y] = "x"
                total_removed += 1
                removed_this_round = True

        print(total_removed)

def count_neighbours(x, y, grid):
    count = 0
    for dx in [-1, 0, 1]:
        for dy in [-1, 0, 1]:
            if dx == 0 and dy == 0:
                continue
            nx, ny = x + dx, y + dy
            if 0 <= nx < len(grid) and 0 <= ny < len(grid[0]):
                if grid[nx][ny] == "@":
                    count += 1
    return count

if __name__ == "__main__":
    main()