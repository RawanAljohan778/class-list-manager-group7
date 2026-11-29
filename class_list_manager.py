# # Class List Manager - Group 7
# MIS 211 Bonus Assignment (GitHub Teamwork)
names = ["Rawan", "Ghaidafares", "Norah", "Reema", "Mashael"]

# ===== Each student adds her function BELOW this line =====
#Written by: Rawan (Task 1)
def count_names(names_list):
    return len(names_list)
#Written by: Ghaida 
def search_name(names, name):
    for n in names:
        if n == name:
            return True
    return False        
# Written by: Mashael (Task 5)
def names_starting_with(names, letter):
    result = []
    for name in names:
        if name.startswith(letter):
            result.append(name)
    return result
# Written by: Norah (Task 3)
def to_upper(names):
    result = []
    for name in names:
        result.append(name.upper())
    return result
# Written by: Reema (task 8)
def remove_duplicates(names):
    unique_names = []
    for name in names:
        if name not in unique_names:
            unique_names.append(name)
    return unique_names
def main():
    print("Welcome to the Class List Manager!")
    print("Unique names:", remove_duplicates(names))
    print("Class list:", names)
    # Each student calls her function here, for example:
    print("Number of names:", count_names(names))
    print("Search Reema:", search_name(names, "Reema"))
    print("Search Sara:", search_name(names, "Sara"))
    print("Names starting with R:", names_starting_with(names, "R"))
    print("Uppercase names:", to_upper(names))
main()
