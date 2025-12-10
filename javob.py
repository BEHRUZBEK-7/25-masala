# Uchta son ichidan eng kattasini for orqali topish

sonlar = []
for _ in range(3):
    son = float(input("Son kiriting: "))
    sonlar.append(son)

eng_katta = sonlar[0]
for son in sonlar[1:]:
    if son > eng_katta:
        eng_katta = son

print(f"Eng katta son: {eng_katta}")