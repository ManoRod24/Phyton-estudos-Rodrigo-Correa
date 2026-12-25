# Escreva um programa que leia um valor em metros e o exiba convertido em centímetros e milímetros.

dist = int(input("Uma distancia em metros: "))

km = (dist / 1000)
hm = (dist / 100)
dam = (dist / 10)
dcm = (dist * 10)
cm = (dist * 100)
mm = (dist * 1000)


print("A medida de {} metros corresponde a:" .format(dist))
print(km,"km")
print(hm,"hm")
print(dam,"dam")
print(dcm,"dcm")
print(cm,"cm")
print(mm,"mm")