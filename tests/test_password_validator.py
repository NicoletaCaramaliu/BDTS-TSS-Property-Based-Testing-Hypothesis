
import string

from hypothesis import given, strategies as st
from src.password_validator import valideaza_parola


SPECIALE = "!@#$%&*?"
LITERE_MICI = string.ascii_lowercase
LITERE_MARI = string.ascii_uppercase
CIFRE = string.digits


# TEST 1: Parole prea scurte
@given(st.text(max_size=7))
def test_parole_prea_scurte(parola):
    assert valideaza_parola(parola) is False


# TEST 2: Parole prea lungi
@given(st.text(min_size=33, max_size=50))
def test_parole_prea_lungi(parola):
    assert valideaza_parola(parola) is False


# TEST 3: Parole fara cifre
@given(
    st.text(
        alphabet=LITERE_MICI + LITERE_MARI + SPECIALE,
        min_size=8,
        max_size=32
    )
)
def test_parole_fara_cifre(parola):
    assert valideaza_parola(parola) is False


# TEST 4: Parole fara caractere speciale
@given(
    st.text(
        alphabet=LITERE_MICI + LITERE_MARI + CIFRE,
        min_size=8,
        max_size=32
    )
)
def test_parole_fara_speciale(parola):
    assert valideaza_parola(parola) is False


# TEST 5: Parole cu spatii
@given(
    st.text(
        alphabet=LITERE_MICI + LITERE_MARI + CIFRE,
        min_size=7,
        max_size=31
    )
)
def test_parole_cu_spatii(parola):
    parola_cu_spatiu = parola + " "
    assert valideaza_parola(parola_cu_spatiu) is False



@st.composite
def parole_valide(draw):
    # Alegem cate un caracter obligatoriu
    majuscula = draw(st.sampled_from(LITERE_MARI))
    minuscula = draw(st.sampled_from(LITERE_MICI))
    cifra = draw(st.sampled_from(CIFRE))
    special = draw(st.sampled_from(SPECIALE))

    # Generam alte caractere permise
    rest = draw(
        st.lists(
            st.sampled_from(
                LITERE_MICI + LITERE_MARI + CIFRE + SPECIALE
            ),
            min_size=4,
            max_size=28
        )
    )
    # Construim o parola de 8-32 caractere
    caractere = [majuscula, minuscula, cifra, special] + rest

    # Amestecam pozitiile caracterelor
    caractere = draw(st.permutations(caractere))

    return "".join(caractere)

# TEST 6: Parolele generate ca valide sunt acceptate
@given(parole_valide())
def test_parole_valide(parola):
    assert valideaza_parola(parola) is True

