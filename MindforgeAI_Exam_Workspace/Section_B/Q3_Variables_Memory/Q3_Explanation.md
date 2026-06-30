1. The Integers (Immutable Objects)

a = 25: Python creates an integer object with the value 25 in memory and binds the variable name a to point to this object.

b = a: Python does not create a new integer. Instead, it creates a new name tag, b, and points it to the exact same object in memory that a is pointing to.

c = 25: You might expect Python to create a new 25 object here. However, Python optimizes memory by pre-allocating small integers (from -5 to 256). Because 25 falls in this range, Python simply points the variable c to the already existing 25 object in memory.

Result: a, b, and c all point to the exact same memory address.

2. The Lists (Mutable Objects)

names = ["Asha", "Riya"]: Python creates a new list object in memory containing references to the string objects "Asha" and "Riya". The variable names points to this list.

same_names = names: Just like with b = a, Python does not copy the list. It simply creates a new reference, same_names, and points it to the exact same list object in memory as names.

same_names.append("Neha"): This modifies the list object in place. Because both names and same_names point to this single list object, printing either of them will show the updated list: ["Asha", "Riya", "Neha"].