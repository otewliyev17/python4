san_jazin = input("8 san yaki harip jazin: ") 

while True:
    print("1) Sortlaw")
    print("2) Ters aylandiriw")
    print("3) 1-haripti bas harip qiliw")
    print("4) Barin bas harip qiliw")
    print("5) Barin sanlarga aylandiriw")
    print("6) Listke jana san qosiw")
    print("7) Listti korsetiw")
    print("8) Oshirip yaki tozalaw")

    tanlaw = input("Tanlan: ")

    if tanlaw == "1":
        x = input("Sortlamaqshi bolgan son yaki haripti jazin: ")
        print("Natiyje:", "".join(sorted(x)))

    elif tanlaw == "2":
        x = input("Ters aylandirmaqshi bolgan san yaki harip: ")
        print("Natiyje:", x[::-1]) 

    elif tanlaw == "3":
        x = input("Soz jazin: ")
        print("Natiyje:", x.capitalize())

    elif tanlaw == "4":
        x = input("Soz jazin: ")
        print("Natiyje:", x.upper())

    elif tanlaw == "5":
        x = input("Soz jazin: ")
        

    elif tanlaw == "6":
        list = input("List elementlerin jazin: ").split()
        qosilatugin = input("Qosilatugin element: ")
        list.append(qosilatugin)
        print("Natiyje:", list)

    elif tanlaw == "7":
        list = input("List elementlerin jazin: ").split()
        print("List:", list)

    elif tanlaw == "8":
        lst = input("Oshiriw: ").clear()
        print("1) Birewin ochiriw")
        print("2) Barin tazalaw")
