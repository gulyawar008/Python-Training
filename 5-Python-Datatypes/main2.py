admins= {"alice", "bob", "charlie"}
editors = {"lisa", "john", "bob"}

powers = {"edit", "sign"}

admins.add("john")  

print("alice" in admins)
print(admins | editors)
print(admins & editors)     
print(admins - editors)    
print(admins ^ editors) 


edge_weights = {
    frozenset({"A", "B"}): 5,
    frozenset({"B", "C"}): 3,
}

print(edge_weights)

# Create a frozenset from an iterable (like a list or tuple)
fs = frozenset([1, 2, 3, 2])
print(fs)  # frozenset({1, 2, 3}) — duplicates are removed automatically

# Empty frozenset
empty_fs = frozenset()

# Valid as a dictionary key or set element
permissions = {frozenset(["read", "write"]): "editor"}

print(fs)
print(permissions)




raw = "Hello 🚀".encode("utf-8")   # str -> bytes
print(raw[0])                      # 72 (ASCII 'H' as int)
text = raw.decode("utf-8")  

print(raw)
print(text)


print(bytes(4))

print(b"4"[0])      # 52  (ASCII code of '4')
print(b"Hello"[0])  # 72  (ASCII code of 'H')
print(bytes(4)[0])  # 0

x = b"Hello"
print(x)

data_bytes = bytes(b'\xff\xfe\xfd')
print(data_bytes)
print(data_bytes[1])
print(data_bytes[0:2])


packet = bytearray(b"\x01\x00\xFF")
packet[1] = 0x42                   # In-place mutation (no copy)
packet.append(0x0A)




