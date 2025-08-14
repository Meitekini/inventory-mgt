from inventory.manager import InventoryManager
from inventory.storage import JSONStorage


def main():
	storage = JSONStorage()
	manager = InventoryManager(storage)
	print("=== Inventory Management System")
	while True:
		print("=== How can I help you today?")
		print("1. Add Item")
		print("2. View Inventory")
		print("3. Delete Item")
		print("4. Exit")
		choice = input("Choose an option: ")

		if choice == "1":
			name = input("Item name: ")
			category = input("Category: ")
			quantity = int(input("Quantity: "))
			price = float(input("Price: "))
			manager.add_item(name, category, quantity, price)	
		elif choice == "2":
			manager.view_items()
		elif choice == "3":
			identifier = input("Enter item name or number to delete: ")
			manager.delete_item(identifier)
		elif choice == "4":
			print("Goodbye !")
			break
		else:	
			print("Invalid choice")


if __name__ == '__main__':
	main()