# Write your solution here
std = int(input("How many students on the course? "))
gs = int(input("Desired group size? "))
groups = std // gs
mod = std % gs
if mod  > 0:
    groups = groups + 1
print("Number of groups formed: ", groups)