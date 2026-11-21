
from collections import Counter
from hypothesis import given, strategies as st
from src.insertion_sort import insertion_sort


# Generarea listelor
liste = st.lists(
    st.integers(min_value=-100, max_value=100),
    min_size=0,
    max_size=30
)


# Proprietatea 1: elementele sunt ordonate crescator
@given(liste)
def test_ordonare(lista):
    rezultat = insertion_sort(lista)

    assert all(
        rezultat[i] <= rezultat[i + 1]
        for i in range(len(rezultat) - 1)
    )

# Proprietatea 2: se pastreaza toate elementele
@given(liste)
def test_pastrare_elemente(lista):
    rezultat = insertion_sort(lista)

    assert Counter(rezultat) == Counter(lista)


# Proprietatea 3: sortarea este idempotenta
@given(liste)
def test_idempotenta(lista):
    rezultat = insertion_sort(lista)

    assert insertion_sort(rezultat) == rezultat

# Proprietatea 4: lista initiala nu este modificata
@given(liste)
def test_lista_originala(lista):
    copie = lista.copy()

    insertion_sort(lista)

    assert lista == copie

