import os
import argparse


def password_viever():

    print("Questo programma è stato creato da: G.HACK")

    parser = argparse.ArgumentParser(description="Password wiewer")

    parser.add_argument('-W', type=str, default='null', help='Word list estensioni')
    parser.add_argument('-G', type=str, default='null', help='Word list per più gruppi')
    parser.add_argument('-A', type=str, default='null', help='Word list per frasi da segnalare')


    args = parser.parse_args()
    
    if f"{args.W}" == "null":
        print("Non hai inserito nessun file usa -W tua_wordlist")
        exit(1)

    if f"{args.G}" == "null":
        print(r"Non hai inserito nessun file usa -G tua_wordlist_gruppi/o")
        exit(1)

    if f"{args.A}" == "null":
        print(r"Non hai inserito nessun file usa -A tua_wordlist_frasi")
        exit(1)

    

    if not os.path.isfile(args.W):
        print(f"File {args.W} non trovato per estensioni")
        exit(1)

    if not os.path.isfile(args.G):
        print(f"File {args.G} non trovato per gruppi")
        exit(1)

    if not os.path.isfile(args.A):
        print(f"File {args.A} non trovato per frasi")
        exit(1)
    
    attenzione = []

    with open(args.A, "r") as frasi:
        for i in frasi:
            attenzione.append(i.strip())

    estensioni = []

    cont = 0

    with open(args.W, "r") as wordlist:
        for i in wordlist:
            estensioni.append(i.strip())
            cont = cont + 1

    os.system("touch risultati.txt")

    gruppi = []

    with open(args.G, "r") as gruppo:
        for i in gruppo:
            gruppi.append(i.strip())

    

    file_da_controllare = []
    

    print("Perfavore attendi sto cercando i file...")


    for i in estensioni:
        print(f"Mancano ancora {cont} tipi di estensioni ora sto controllando per {i}")
        cont = cont - 1
        for j in gruppi:
            os.system(f"""find / -type f -name "*.{i}" -group {j} 2>/dev/null >> risultati.txt""")
        
    
    print("-" * 200)
    print("Risultati della ricerca: ")
    os.system("cat risultati.txt")
    print("-" * 200)

    print("Cerco config con password esposte...")

    os.system("env")
    
    print("Controllo i file estatti...")

    with open ("risultati.txt", "r") as file:
        for i in file:
            file_da_controllare.append(i.strip())

    verifica = False

    for i in file_da_controllare:
        try:
            with open (f"{i}", "r", errors="ignore") as controllo:
                for j in attenzione:
                    if j in controllo.read().lower() :
                        print(f"Attenzione il file {i} potrebbe contenere una password")
                        verifica = True
        except:
            continue

    
    if verifica == False:
        print("Purtroppo non sono state trovate delle possibili password")
    
password_viever()
