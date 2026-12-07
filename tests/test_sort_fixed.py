
from collections import Counter
from hypothesis import given, strategies as st

from src.insertion_sort_fixed import insertion_sort_fixed


liste = st.lists(
    st.integers(min_value=-10, max_value=10),
    min_size=0,
    max_size=20
)


@given(liste)
def test_ordonare_fixed(lista):
    rezultat = insertion_sort_fixed(lista)

    assert all(
        rezultat[i] <= rezultat[i + 1]
        for i in range(len(rezultat) - 1)
    )


@given(liste)
def test_pastrare_elemente_fixed(lista):
    rezultat = insertion_sort_fixed(lista)

    assert Counter(rezultat) == Counter(lista)
