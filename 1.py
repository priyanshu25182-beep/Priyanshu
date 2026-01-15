def arrange_almirah():
    print("--- Almirah Organization System ---")
    
    # 2. Take input as number of shelves
    try:
        n = int(input("Enter the number of shelves available: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    # 3. Identify categories
    # 4. Calculate frequency (represented here by a score 1-10)
    clothes_data = [
        {"category": "Formal Wear", "frequency": 5},
        {"category": "Casual Wear", "frequency": 10},
        {"category": "Traditional Wear", "frequency": 2},
        {"category": "Sportswear", "frequency": 7},
        {"category": "Winter Wear", "frequency": 1}
    ]

    # 5. Sort clothing categories based on usage frequency (High to Low)
    sorted_clothes = sorted(clothes_data, key=lambda x: x['frequency'], reverse=True)

    # Initialize empty almirah shelves
    almirah = {i: "Empty" for i in range(1, n + 1)}

    # 6 & 7. Assign categories to shelves based on accessibility
    # Logic: Middle shelves (center of the range) get high frequency items
    middle_index = (n + 1 ) // 2 if n % 2 != 0 else n // 2
    
    print("\n--- Organizing Process ---")
    
    for i, item in enumerate(sorted_clothes):
        if i >= n:
            print(f"Note: No shelf space left for {item['category']}.")
            continue
            
        # Simplistic mapping: 
        # Most frequent goes to middle, then spreads to top/bottom
        if i == 0:
            shelf_num = middle_index or 1
        elif i % 2 == 1:
            shelf_num = max(1, middle_index - ((i+1)//2))
        else:
            shelf_num = min(n, middle_index + (i//2))
            
        # 8, 9, 10, 11. Finalizing shelf
        almirah[shelf_num] = f"[{item['category'].upper()}] - Folded & Labeled"

    # Display Final Result
    print("\n--- Final Almirah Arrangement ---")
    for shelf, content in sorted(almirah.items()):
        status = "Eye-Level (Easy Access)" if shelf == middle_index else "Standard Access"
        print(f"Shelf {shelf}: {content} ({status})")

# 1 & 12. Start and End
if __name__ == "__main__":
    arrange_almirah()