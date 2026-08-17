mebleg=int(input("alis-veris mebleginizi daxil edin"))
if 0<mebleg<=50:
    qiymet=mebleg
elif 51<=mebleg<=100:
    qiymet=mebleg*0.95
elif 101<=mebleg<=200:
    qiymet=mebleg*0.9
elif 201<=mebleg<=500:
    qiymet=mebleg*0.85
elif 501<=mebleg:
    qiymet=mebleg*0.8
else:
    print("mebleginizi duzgun daxil edin")

kart=input("kartiniz var? beli veya xeyir")
if kart=="beli":
    qiymet=qiymet*0.95
elif kart=="xeyir":
    qiymet=qiymet
else:
    print("yalniz beli veya xeyir")

print(f'ilkin mebleginiz={mebleg},yekun qiymet={qiymet}')