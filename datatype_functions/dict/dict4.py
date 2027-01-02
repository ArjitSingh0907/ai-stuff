info = {"name" : "ratul", "code" : 443, "job" : "analyst"}
print(info.keys())
print(info.values())

for key in info.keys():
    print(info[key])

for key in info.keys():
    print(f"the values corresponding to key {key} is {info[key]}")