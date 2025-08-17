class Player:
    def __init__(self):
        self.inventory=[]
        self.health = 100
        self.max_inventory_size = 5

    def add_item(self, item):
        if len(self.inventory) < self.max_inventory_size:
            self.inventory.append(item)
            print(f"You picked up an item: {item}")
            return True
        else: 
            print("Your inventory is full!!")
            return False
    
    def throw_item(self, item):
        if item in self.inventory:
            self.inventory.remove(item)
            print(f"You have thrown: {item} from your inventory.")
            return True
        else: 
            print(f"You don't have {item} in your inventory.")
            return False
        
    def display_inventory(self):
        print("----------------")
        if not self.inventory:
            print("Your inventory is empty.")
        else:
            for item in self.inventory:
                print(f"- {item}")
        print("----------------")


if __name__ == "__main__":
    player = Player()
    player.add_item("sword")
    player.add_item("shield")
    player.display_inventory()
    player.add_item("potion")
    player.add_item("map")
    player.add_item("key")
    player.add_item("another potion") 
    player.throw_item("shield")
    player.display_inventory()