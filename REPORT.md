# Face Recognition with Eigenfaces: report

## Obiettivo
Proiettare immagini di volti allineati in un sottospazio PCA (calcolata via SVD), classificarle e capire quanto la varianza spiegata sia legata all'accuratezza di riconoscimento.

## Stato
- [x] M1. Dataset, split senza leakage, preprocessing
- [ ] M2. Centratura, SVD compatta, proiezione, ricostruzione, eigenfaces
- [ ] M3. Varianza spiegata ed errore di ricostruzione al variare di k
- [ ] M4. 1-NN nello spazio PCA e baseline sui pixel
- [ ] M5. Sensibilità a k, illuminazione, occlusione, numero di campioni
- [ ] M6. Analisi degli errori e delle componenti principali

## Vincoli dalla traccia
- k non va scelto usando le etichette del test.
- Confrontare la soglia sulla varianza con la scelta su validation.
- Discutere perché molta varianza spiegata non implica alta accuratezza.

## M1. Dati e preprocessing
- **Dataset:** Extended Yale B cropped, copia in PNG su Kaggle (`tbourton/extyalebcroppedpng`): 38 soggetti, solo posa frontale P00, circa 64 illuminazioni ciascuno. Da citare: Georghiades et al. (2001) e Lee et al. (2005).
- **Linguaggio:** Python con NumPy.
- **Preprocessing:** scala di grigi, ridimensionamento a 84×96 (bilineare), valori in [0, 1]. Escluse le immagini *Ambient*.
- **Split:** 50% train, 20% validation, 30% test, stratificato per soggetto, seed 0.
- **Leakage:** media ed eigenfaces si calcolano solo sul train; k si sceglie sulla validation.
- **Risultato del caricamento:** 2414 immagini, 38 soggetti, matrice X di 8064 × 2414 (84×96 pixel).
- **Insiemi:** train 1209, validation 490, test 715.

## Diario
### 24/12/2026
Creata la struttura iniziale del repo.
Scelti Extended Yale B e Python. Scritto il codice di M1 (`src/data.py`), non ancora eseguito sui dati.
Aggiunto il download con `kagglehub`; cambiata la versione del dataset.
Passati alla copia della cropped ufficiale (38 soggetti), sempre tramite `kagglehub`.
Eseguito M1 sui dati: conteggi come attesi.