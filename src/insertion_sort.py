
def insertion_sort(lista):
    rezultat = lista.copy()

    for i in range(1, len(rezultat)):
        valoare = rezultat[i]
        j = i - 1

        while j >= 0 and rezultat[j] > valoare:
            rezultat[j + 1] = rezultat[j]
            j -= 1

        rezultat[j + 1] = valoare

    return rezultat
