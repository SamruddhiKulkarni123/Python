Data = bytes([65,97,98])

print(Data)
print(type(Data))
print(Data[0])

Data[0] = 66                #Error : Because bytes are immutable
print(Data[0])