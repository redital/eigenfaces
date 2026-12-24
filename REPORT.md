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

## Decisioni aperte
- Dataset
- Linguaggio

## Diario
### 24/12/2026
Creata la struttura iniziale del repo.
