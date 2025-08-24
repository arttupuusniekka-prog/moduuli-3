#kysytään sukupuoli
sukupuoli = input("Mikä on biologinen sukupuolesi(nainen/mies): ")
#kysytään naisen hemoglobiiniarvoa:
if sukupuoli == "nainen":
    hemoglobiini = int(input("Anna hemoglobiiniarvosi (g/l): "))

    if hemoglobiini < 117:
        print("Hemoglobiiniarvo on alhainen.")
    elif hemoglobiini <= 175:
        print("Hemoglobiiniarvo on normaali.")
    else:
        print("Hemoglobiiniarvo on korkea.")
#kysytään miehen hemoglobiiniarvoa:
if sukupuoli == "mies":
    hemoglobiini = int(input("Anna hemoglobiiniarvosi (g/l): "))
    if hemoglobiini < 134:
        print("Hemoglobiiniarvo on alhainen.")
    elif hemoglobiini <= 195:
        print("Hemoglobiiniarvo on normaali.")
    else:
        print("Hemoglobiiniarvo on korkea.")

#molemmille annetaan arvon mukainen vastaus.