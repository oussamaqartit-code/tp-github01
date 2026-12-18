patient_A = [36.8, 37.2, 37.0, 36.9]
patient_B = [37.1, 38.0, 37.5, 37.3]
# 1
mesures = patient_A + patient_B
print(mesures)
# 2
s = 0
for x in mesures:
    s = s + x
print(s / len(mesures))
# 3
print(max(mesures))
# 4
print(min(mesures))
# 5
for x in mesures:
    if x > 37.5:
        print(x)
# 6
mesures.sort()
print(mesures)