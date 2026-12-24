# Face Recognition with Eigenfaces: report

## Obiettivo
Proiettare immagini di volti allineati in un sottospazio PCA (calcolata via SVD), classificarle e capire quanto la varianza spiegata sia legata all'accuratezza di riconoscimento.

## Stato
- [ ] M1. Dataset, split senza leakage, preprocessing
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
- **Dataset:** Extended Yale B, versione Kaggle `jensdhondt/extendedyaleb-cropped-full` (non ufficiale): 16.380 immagini, ritagliate automaticamente con un face detector, 28 soggetti. Usiamo solo la posa frontale P00. Da citare: la versione Kaggle e Georghiades et al. (2001).
- **Linguaggio:** Python con NumPy.
- **Preprocessing:** scala di grigi, ridimensionamento a 84×96 (bilineare), valori in [0, 1]. Escluse le immagini *Ambient* e le pose diverse da P00.
- **Split:** 50% train, 20% validation, 30% test, stratificato per soggetto, seed 0.
- **Leakage:** media ed eigenfaces si calcolano solo sul train; k si sceglie sulla validation.
- **Da verificare sui dati:** numero di immagini caricate e dimensioni dei tre insiemi.

## Diario
### 24/12/2026
Creata la struttura iniziale del repo.
Scelti Extended Yale B e Python. Scritto il codice di M1 (`src/data.py`), non ancora eseguito sui dati.
Aggiunto il download con `kagglehub`; cambiata la versione del dataset.
