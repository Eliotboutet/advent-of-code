def main():
    with open("2025/7/input.txt", "r") as file:
        lines = file.readlines()
        grid = [[char for char in line.strip()] for line in lines]

        # Grille de comptage: combien de chemins passent par chaque case
        counts = [[0 for _ in line] for line in grid]

        for x in range(len(grid)):
            for y in range(len(grid[x])):
                if grid[x][y] == "S":
                    counts[x][y] = 1

                if counts[x][y] > 0:
                    if x + 1 < len(grid):
                        if grid[x+1][y] == '^':
                            counts[x+1][y-1] += counts[x][y]
                            counts[x+1][y+1] += counts[x][y]
                        elif grid[x+1][y] == '.':
                            counts[x+1][y] += counts[x][y]


## Print better like a matrix
        for row in counts:
            print(" ".join(str(x) for x in row))    
        print("\n")
        total = sum(counts[-1])
        print(total)

if __name__ == "__main__":
    main()