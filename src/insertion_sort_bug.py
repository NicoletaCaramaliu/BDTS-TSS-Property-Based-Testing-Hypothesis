
from src.insertion_sort import insertion_sort


def insertion_sort_bug(lista):
    # BUG intentionat: eliminarea duplicatelor
    lista_fara_duplicate = list(set(lista))

    return insertion_sort(lista_fara_duplicate)
