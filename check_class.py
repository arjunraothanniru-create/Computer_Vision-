import os

classes = set()

path = r"C:\CARDS_PROJECT\data\annotations"

for file in os.listdir(path):
    if file.endswith(".txt") and file != "all_labels.txt":
        with open(os.path.join(path, file), "r") as f:
            for line in f:
                classes.add(int(line.split()[0]))

print("Classes:", sorted(classes))
print("Total Classes:", len(classes))
print("Max Class ID:", max(classes))