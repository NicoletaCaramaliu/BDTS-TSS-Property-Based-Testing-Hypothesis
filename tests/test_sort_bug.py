
from collections import Counter
from hypothesis import given, strategies as st

from src.insertion_sort_bug import insertion_sort_bug


liste = st.lists(
    st.integers(min_value=-10, max_value=10),
    min_size=0,
    max_size=20
)


#test1- Verificam daca rezultatul este ordonat
@given(liste)
def test_ordonare_bug(lista):
    rezultat = insertion_sort_bug(lista)

    assert all(
        rezultat[i] <= rezultat[i + 1]
        for i in range(len(rezultat) - 1)
    )


#test2- Verificam pastrarea elementelor
@given(liste)
def test_pastrare_elemente_bug(lista):
    rezultat = insertion_sort_bug(lista)

    assert Counter(rezultat) == Counter(lista)
