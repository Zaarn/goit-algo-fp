import matplotlib.pyplot as plt
import math
def pifagor_tree(x, y, angle, length, depth):
    if depth == 0:
        return
    
    # Calculate the end point of the current branch
    end_x = x + length * math.cos(math.radians(angle))
    end_y = y + length * math.sin(math.radians(angle))

    plt.plot([x, end_x], [y, end_y], linewidth=1, color='green')
    
    # Recursively draw the left and right branches
    pifagor_tree(end_x, end_y, angle - 45, length *0.7, depth - 1)
    pifagor_tree(end_x, end_y, angle + 45, length *0.7, depth - 1)

depth = int(input("Вкажіть рівень рекурсії: "))
# Generate the Pifagor tree with a specified depth
plt.figure(figsize=(8, 8))
pifagor_tree(0, 0, 90, 100, depth)
plt.axis('equal')
plt.axis('off')
plt.show()