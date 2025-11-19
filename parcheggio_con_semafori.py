from multiprocessing import Process, Value, Semaphore # Multiprocessing e variabili condivise tra processi
import time
import random




def entra(contatore, semaphore, targa:str):
    time.sleep(random.uniform(0.1, 10))  # Simulo il tempo di attesa ad arrivare alla sbarra
    print(f"❔La macchina con targa {targa} vuole entrare nel parcheggio")


    # La sezione critica è gestita da un semaphore
    with semaphore:

        if (int(contatore.value) > 0):
            print(f" ----> La macchina {targa} sta facendo ingresso nel parcheggio")

            time.sleep(random.uniform(0.5, 2.0))
            
            contatore.value -= 1

            print(f"✅ La macchina {targa} ha fatto ingresso nel parcheggio. Posti ora disponibili: {contatore.value}")
        else:
            print(f"❌ La macchina {targa} non ha trovato parcheggio")



if __name__ == '__main__':

    # Dichiaro il contatore di parcheggi
    postiDisponibili = Value('i', 10)

    # Dichiaro un Semaphore in modo da limitare l'accesso alla sezione critica da parte di più processi
    semaphore = Semaphore(1)



    processi:list = []
    N = 20 # Numero di macchine simulate

    for i in range(N):
        processi.append(Process(target=entra, args=(postiDisponibili, semaphore, f"{i}")))



    # Inizializzo i processi
    for processo in processi:
        processo.start()


    for processo in processi:
        processo.join()


    print("Programma parcheggio terminato")
    print(f"Risultato aspettato: {0}")
    print(f"Risultato finale: {postiDisponibili.value}")