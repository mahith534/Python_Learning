# While loop
items_checked = 0
max_items = 5

while items_checked < max_items:
    items_checked += 1
    
    # 1. CONTINUE: Skip item #2
    if items_checked == 2:
        print(f"Item {items_checked}: Empty box, skipping...")
        continue  # Jumps back to top

    # 2. BREAK
    if items_checked == 99:
        print(f"Item {items_checked}: Critical damage found! Stopping line.")
        break  # Exits the loop completely and skips the 'else' block

    print(f"Item {items_checked}: Passed inspection.")

else:
    # 3. ELSE: Only runs if the loop finishes naturally without hitting a 'break'
    print("All items inspected successfully! No critical errors.")

# Output:
# Item 1: Passed inspection.
# Item 2: Empty box, skipping...
# Item 3: Passed inspection.
# Item 4: Passed inspection.
# Item 5: Passed inspection.
# All items inspected successfully! No critical errors.


# For loop
fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    break
  if x == "apple":
    continue
  print(x)
# No output because the loop breaks before reaching the print statement for "cherry"

# Range
for x in range(6):
  print(x)
'''
0
1
2
3
4
5
'''
for x in range(2, 6):
  print(x)
'''
2
3
4
5
'''
for x in range(2, 30, 3):
  print(x)
'''
2
5
8
11
14
17
20
23
26
29
'''
# Nested loops
adj = ["red", "big", "tasty"]
for x in adj:
  for y in fruits:
    print(x, y)
'''
red apple
red banana
red cherry
big apple
big banana
big cherry
tasty apple
tasty banana
tasty cherry
'''