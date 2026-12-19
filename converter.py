# def convert(choice, val):
#     table = {
#         "1": val * 0.621371,          # KM -> Miles
#         "2": (val * 9 / 5) + 32,      # C -> F
#         "3": val / 85.0,              # Approx INR -> USD
#     }
#     return table.get(choice)

# print("1. KM->Miles  2. C->F  3. INR->USD")
# c = input("Choice: ").strip()
# v = float(input("Value: "))
# res = convert(c, v)
# print("Result:", round(res, 2) if res is not None else "Invalid")