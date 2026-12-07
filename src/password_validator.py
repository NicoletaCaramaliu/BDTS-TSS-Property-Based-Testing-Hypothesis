
import string
CARACTERE_SPECIALE = "!@#$%&*?"

def valideaza_parola(parola):
    # Verificam daca parola are lungimea corecta
    if not 8 <= len(parola) <= 32:
        return False

    # Acceptam doar caracterele permise
    caractere_permise = (
        string.ascii_letters
        + string.digits
        + CARACTERE_SPECIALE
    )

    if any(c not in caractere_permise for c in parola):
        return False

    # Verificam regulile parolei
    are_majuscula = any(c in string.ascii_uppercase for c in parola)
    are_minuscula = any(c in string.ascii_lowercase for c in parola)
    are_cifra = any(c in string.digits for c in parola)
    are_special = any(c in CARACTERE_SPECIALE for c in parola)

    return (
        are_majuscula
        and are_minuscula
        and are_cifra
        and are_special
    )
