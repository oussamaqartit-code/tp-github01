temperatures=[36.8, 37.1, 37.5, 38.2, 37.4]
print(temperatures)
print(temperatures[0],temperatures[1])
print(temperatures[2])
temperatures.append(37.2)
print(temperatures)
temperatures[1] = 37
print(temperatures)
temperatures.remove(38.2)
print(temperatures)
length = len(temperatures)
print(length)
MY=sum(temperatures)/length
print(MY)
print(max(temperatures))
print(min(temperatures))
for i in temperatures:
    if i > 37.5:
        print(i)