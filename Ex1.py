class Node:
	def __init__(self, data=None):
		self.data = data
		self.next = None


class LinkedList:
	def __init__(self):
		self.head = None


	def insert_at_beginning(self, data):
		new_node = Node(data)
		new_node.next = self.head
		self.head = new_node

	def insert_at_end(self, data):
		new_node = Node(data)
		if self.head is None:
			self.head = new_node
		else:
			cur = self.head
			while cur.next:
				cur = cur.next
			cur.next = new_node

	def insert_after(self, prev_node: Node, data):
		if prev_node is None:
			print("Попереднього вузла не існує.")
			return
		new_node = Node(data)
		new_node.next = prev_node.next
		prev_node.next = new_node

	def delete_node(self, key: int):
		cur = self.head
		if cur and cur.data == key:
			self.head = cur.next
			cur = None
			return
		prev = None
		while cur and cur.data != key:
			prev = cur
			cur = cur.next
		if cur is None:
			return
		prev.next = cur.next
		cur = None

	def search_element(self, data: int) -> Node | None:
		cur = self.head
		while cur:
			if cur.data == data:
				return cur
			cur = cur.next
		return None

	def print_list(self):
		current = self.head
		while current:
			print(current.data)
			current = current.next
	
	def reverse_list(self):
		prev = None
		current = self.head
		while current:
			next_node = current.next
			current.next = prev
			prev = current
			current = next_node
		self.head = prev
	
	def get_middle(self):
		slow = self.head
		fast = self.head.next

		while fast is not None and fast.next is not None:
			slow = slow.next
			fast = fast.next.next

		return slow
	def merge_sort(self):
		if self.head is None or self.head.next is None:
			return self.head

		middle = self.get_middle()
		left = LinkedList()
		right = LinkedList()
		left.head = self.head
		right.head = middle.next
		middle.next = None
		left.head = left.merge_sort()
		right.head = right.merge_sort()
		self.head = self.merge(left.head, right.head)

		return self.head

		
		
	def merge(self, left, right):
		dummy = Node(0)
		current = dummy

		while left is not None and right is not None:
			if left.data <= right.data:
				current.next = left
				left = left.next
			else:
				current.next = right
				right = right.next

			current = current.next

		if left is not None:
			current.next = left
		else:
			current.next = right

		return dummy.next
	
	def unite(self, other):
		if self.head is None:
			self.head = other.head
			return
		if other.head is None:
			return

		cur = self.head
		while cur.next:
			cur = cur.next
		cur.next = other.head
llist = LinkedList()

# Вставляємо вузли в початок
llist.insert_at_beginning(5)
llist.insert_at_beginning(10)
llist.insert_at_beginning(15)

# Вставляємо вузли в кінець
llist.insert_at_end(20)
llist.insert_at_end(25)

# Друк зв'язного списку
print("Зв'язний список:")
llist.print_list()

# Видаляємо вузол
llist.delete_node(10)

print("\nЗв'язний список після видалення вузла з даними 10:")
llist.print_list()

# Пошук елемента у зв'язному списку
print("\nШукаємо елемент 15:")
element = llist.search_element(15)
if element:
	print(element.data)

# Реверс зв'язного списку
llist.reverse_list()

print("\nЗв'язний список після реверсу:")
llist.print_list()
llist.insert_at_end(30)
print("\nЗв'язний список після вставки 30 в кінець:")
llist.print_list()
llist.merge_sort()
print("\nЗв'язний список після сортування злиттям:")
llist.print_list()
llist.insert_at_beginning(1)
print("\nЗв'язний список після вставки 1 в початок:")
llist.print_list()
llist.insert_after(llist.head.next, 2)
print("\nЗв'язний список після вставки 2 після другого вузла:")
llist.print_list()
llist.merge_sort()
print("\nЗв'язний список після сортування злиттям:")
llist.print_list()
another_list = LinkedList()
another_list.insert_at_end(35)
another_list.insert_at_end(40)
print("\nІнший зв'язний список:")
another_list.print_list()
llist.unite(another_list)
print("\nЗв'язний список після об'єднання з іншим списком:")
llist.print_list()