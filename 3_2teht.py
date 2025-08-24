#Menin jo ensitunnin aiheeseen, kun halusin loopin tähän
#A on ikkunallinen hytti autokannen yläpuolella.
#B on ikkunaton hytti autokannen yläpuolella.
#C on ikkunaton hytti autokannen alapuolella.


while True:
    hyttiluokka = input("Anna hyttiluokkasi (LUX, A, B, C): ")

    if hyttiluokka == "LUX":
        print("LUX on parvekkeellinen hytti yläkannella.")
        break
    elif hyttiluokka == "A":
        print("A on ikkunallinen hytti autokannen yläpuolella.")
        break
    elif hyttiluokka == "B":
        print("B on ikkunaton hytti autokannen yläpuolella.")
        break
    elif hyttiluokka == "C":
        print("C on ikkunaton hytti autokannen alapuolella.")
        break
    else:
        print("Virheellinen hyttiluokka. Anna hyttiluokkasi uudelleen: ")