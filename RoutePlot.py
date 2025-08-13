import matplotlib.pyplot as plt

# User inputs for the route file and save this as the filename, make sure you enter the .txt extension
while True:
    filename = input("Enter the next route instructions file or enter STOP to finish: ").strip()

    if filename.upper() == "STOP":
        break

    if not filename.endswith(".txt"):
        print("Please enter a file route file ending with .txt: ")

    # Reads and processes the user specified files
    # Instead of reading in the individual filenames, they user specified filenames are saved under the 'filename' variable previously
    with open(filename, 'r') as file:
        lines = [line.strip().upper() for line in file if line.strip()]
        start_x = int(lines[0])  
        start_y = int(lines[1])  
        directions = lines[2:]   

    # Updates the position based on directions in the file
    def move(x, y, direction):
        if direction == 'N':
            return x, y + 1
        elif direction == 'S':
            return x, y - 1
        elif direction == 'E':
            return x + 1, y
        elif direction == 'W':
            return x - 1, y
        else:
            return x, y


    def in_grid(x, y):
        return 1 <= x <= 12 and 1 <= y <= 12

    x, y = start_x, start_y
    path = [(x, y)]

    for direction in directions:
        x, y = move(x, y, direction)
        if not in_grid(x, y):
            print("Error: The route is outside of the grid.")
            path = None
            break
        path.append((x, y))

    # Plots the valid routes and their coordinates
    if path:
        print("\nRoute Coordinates:")
        for step in path:
            print(step)

        x_coords = [point[0] for point in path]
        y_coords = [point[1] for point in path]

        plt.figure(figsize=(6, 6))
        plt.plot(x_coords, y_coords, marker='o', color='blue', label='Route')
        plt.xlim(0.5, 12.5)
        plt.ylim(0.5, 12.5)
        plt.xticks(range(1, 13))
        plt.yticks(range(1, 13))
        plt.grid(True)
        plt.title(f"Route from file: {filename}")
        plt.legend()
        plt.show()
