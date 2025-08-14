class InventoryManager:
	
	def __init__(self, storage):
		
		self.storage = storage
		self.items = self.storage.load()
	def add_item(self, name, category, quantity, price):
		item = {
			"name": name,
			"category": category,
			"quantity": quantity,
			"price": price,
		}
		self.items.append(item)
		self.storage.save(self.items)
		print(f"Added {name} to inventory. ")

	def view_items(self):
		if not self.items:
			print("Inventory is Empty")
			return
		print("Inventory List: ")	
		for i, item in enumerate(self.items, 1):	
			print(f"{i}. {item['name']} | {item['category']} | Qty: {item['quantity']} | Price: ${item['price']:.2f}")

		print()
	def delete_item(self, identifier):
		if identifier.isdigit():
			index = int(identifier)-1
			if 0<= index < len(self.items):
				removed = self.items.pop(index)
				self.storage.save(self.items)
				print(f"Deleted item: {removed["name"]}")
			else:	
				print("Invalid index")
		else:	
			for item in self.items:
				if item["name"].lower() == identifier.lower():
					self.items.remove(item)
					self.storage.save(self.items)
					print(f" Deleted item: {item['name']}")
				print("Item not found")
		

