class LuggageBag:
    def __init__(self, capacity):
        self.capacity = capacity
        self.main_compartment = []
        self.outer_pockets = []
        self.gaps = []

    def pack_items(self, category, items, packing_method, weight_class):
        """
        Implements Steps 5, 6, 7, 8, and 9 of the algorithm.
        """
        for item in items:
            status = f"{item} ({packing_method})"
            
            # Step 6: Heavy items at the bottom
            if weight_class == "heavy":
                self.main_compartment.insert(0, f"[BOTTOM] {status}")
            
            # Step 10: Frequently used items in outer/top compartments
            elif category == "Frequently Used":
                self.outer_pockets.append(status)
            
            # Step 9: Use gaps for socks/accessories
            elif category == "Accessories":
                self.gaps.append(status)
            
            # Step 7: Rolled daily wear on top
            else:
                self.main_compartment.append(f"[TOP/MIDDLE] {status}")

    def show_luggage(self):
        print("\n--- Luggage Packing Layout ---")
        print("Outer Pockets:", self.outer_pockets)
        print("Main Compartment (Bottom to Top):", self.main_compartment)
        print("Gaps/Corners Filled with:", self.gaps)

def start_packing():
    # 2. Identify destination/weather (Simulated as input)
    destination = "Mountain Resort"
    weather = "Cold"
    print(f"Planning 7-day trip to {destination} ({weather} weather).")

    # 3 & 4. List and Categorize items
    inventory = {
        "Heavy Items": ["Boots", "Heavy Coat"],
        "Daily Wear": ["T-shirts", "Jeans", "Sweaters"],
        "Formal Wear": ["Blazer", "Dress Shirt"],
        "Accessories": ["Socks", "Belts"],
        "Frequently Used": ["Travel Documents", "Charger"]
    }

    my_suitcase = LuggageBag(capacity=20)

    # 5-11. Execute packing rules
    for category, items in inventory.items():
        if category == "Heavy Items":
            my_suitcase.pack_items(category, items, "Folded", "heavy")
        elif category == "Daily Wear":
            # Step 5: Roll clothes to save space
            my_suitcase.pack_items(category, items, "Rolled", "medium")
        elif category == "Formal Wear":
            # Step 8: Protective covers
            my_suitcase.pack_items(category, items, "In Protective Cover", "medium")
        else:
            my_suitcase.pack_items(category, items, "Tucked", "light")

    # 12. Close and End
    my_suitcase.show_luggage()
    print("\nWeight distributed evenly. Luggage closed securely. Ready to go!")

if __name__ == "__main__":
    start_packing()