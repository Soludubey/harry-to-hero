d = {"name": "Alice", "age": 25}

print(d.get("name"))
print(d.keys())
print(d.items())

d.update({"city": "NY"})
d.pop("age")

print(d)