# from collections import Counter

# path = input("File path (.txt): ").strip()
# try:
#     with open(path, "r", encoding="utf-8") as f:
#         text = f.read()
#     lines = text.splitlines()
#     words = text.lower().split()
#     print(f"Lines: {len(lines)}, Words: {len(words)}")
#     print("Top 3:", Counter(words).most_common(3))
# except FileNotFoundError:
#     print("File sapadli nahi.")