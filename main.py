#### Fonction secondaire


def ispalindrome(p):

    p = moulinette(p)
    for i in range(len(p)//2):
        if p[i] != p[-(i+1)]:
            return False
    return True

car = {
    "à" : "a",
    "ä" : "a",
    "â" : "a",
    "ç" : "c",
    "é" : "e",
    "è" : "e",
    "ê" : "e",
    "ë" : "e",
    "î" : "i",
    "ï" : "i",
    "ô" : "o",
    "ö" : "o",
    "ù" : "u",
    "û" : "u",
    "ü" : "u",
    "œ" : "oe",
    " " : "",
    "-" : "",
    "," : "",
    "'" : "",
    "’" : "",
    "?" : "",
    "!" : "",
    "." : "",
    ":" : "",
    ";" : "",
    "(" : "",
    ")" : "",
    "[" : "",
    "]" : "",
    "\"" : "",
    "/" : "",
    "_" : "",
    "…" : ""
    }

def moulinette(a):
    a = a.lower()
    for cle,valeur in car.items():
        a = a.replace(cle,valeur)
    return a

#### Fonction principale


def main():

    # vos appels à la fonction secondaire ici

    for s in ["radar", "kayak", "level", "rotor", "civique", "deifie"]:
        print(s, ispalindrome(s))


if __name__ == "__main__":
    main()