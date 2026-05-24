import uuid
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class Node:
  def __init__(self, key, color="skyblue"):
    self.left = None
    self.right = None
    self.val = key
    self.color = color # Додатковий аргумент для зберігання кольору вузла
    self.id = str(uuid.uuid4()) # Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
  if node is not None:
    graph.add_node(node.id, color=node.color, label=node.val) # Використання id та збереження значення вузла
    if node.left:
      graph.add_edge(node.id, node.left.id)
      l = x - 1 / 2 ** layer
      pos[node.left.id] = (l, y - 1)
      l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
    if node.right:
      graph.add_edge(node.id, node.right.id)
      r = x + 1 / 2 ** layer
      pos[node.right.id] = (r, y - 1)
      r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
  return graph


def draw_tree(tree_root):
  tree = nx.DiGraph()
  pos = {tree_root.id: (0, 0)}
  tree = add_edges(tree, tree_root, pos)

  colors = [node[1]['color'] for node in tree.nodes(data=True)]
  labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)} # Використовуйте значення вузла для міток

  plt.figure(figsize=(8, 5))
  nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors, font_color="red")
  plt.show()


# Створення дерева
root = Node(0)
root.left = Node(4)
root.left.left = Node(5)
root.left.right = Node(10)
root.right = Node(1)
root.right.left = Node(3)

def generate_colors(n):
    

    start_color = (9, 2, 51)     # темно-синій
    end_color = (17, 190, 247)      # світло-блакитний

    colors = []

    for i in range(n):
        ratio = i / max(n - 1, 1)

        r = int(start_color[0] + (end_color[0] - start_color[0]) * ratio)
        g = int(start_color[1] + (end_color[1] - start_color[1]) * ratio)
        b = int(start_color[2] + (end_color[2] - start_color[2]) * ratio)

        color = f"#{r:02x}{g:02x}{b:02x}"
        colors.append(color)

    return colors


def count_nodes(root):
    

    if root is None:
        return 0

    count = 0
    queue = deque([root])

    while queue:
        node = queue.popleft()
        count += 1

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return count


def reset_colors(root):
    

    queue = deque([root])

    while queue:
        node = queue.popleft()
        node.color = "skyblue"

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)


def dfs_visualization(root):
    
    if root is None:
        return

    

    total_nodes = count_nodes(root)
    colors = generate_colors(total_nodes)

    stack = [root]
    step = 0
    visited_order = []

    while stack:
        node = stack.pop()

        node.color = colors[step]
        visited_order.append(node.val)

        

        step += 1

        
        if node.right:
            stack.append(node.right)

        if node.left:
            stack.append(node.left)

    print("Порядок DFS:", visited_order)
    draw_tree(root)
    reset_colors(root)


def bfs_visualization(root):
    

    if root is None:
        return

    

    total_nodes = count_nodes(root)
    colors = generate_colors(total_nodes)

    queue = deque([root])
    step = 0
    visited_order = []

    while queue:
        node = queue.popleft()

        node.color = colors[step]
        visited_order.append(node.val)

        

        step += 1

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    print("Порядок BFS:", visited_order)
    draw_tree(root)
    reset_colors(root)


# Візуалізація DFS та BFS
dfs_visualization(root)
bfs_visualization(root)

# Візуалізація початкового дерева
draw_tree(root)