#kysytään vuosiluku

vuosi = int(input("Anna vuosiluku: "))
if vuosi % 4 == 0 and vuosi % 400 == 0:
    print(f"vuosi {vuosi} on karkausvuosi")
else:
    print("vuosi ei ole karkausvuosi")