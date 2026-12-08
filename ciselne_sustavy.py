#1.z desiatkovej do inej ciselnej sustavy
og_cislo= int(input("cislo "))
sustava = int(input("sustavu "))
new_cislo = []

while True:
    print(" = ",og_cislo // sustava ,"zv. ", og_cislo % sustava)
    new_cislo.append(og_cislo % sustava)
    og_cislo = og_cislo // sustava
#Running-code-safeguard
    print(og_cislo)
    print(sustava)
    print(new_cislo)
    if og_cislo // sustava == 0:
        new_cislo.append(og_cislo % sustava)
        break

new_cislo.reverse()
print(f"Toto cislo {og_cislo} v sustave {sustava} je: {new_cislo} {sustava}")