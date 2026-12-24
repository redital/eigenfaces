# 8. Face Recognition with Eigenfaces

**Main topics:** Data matrices; PCA; SVD; dimensional reduction; classification  
**Suggested level:** Medium

**Guiding research question.** How many principal components are needed to represent identity-relevant variation, and which variations does PCA capture instead?

## Problem and learning objectives
Vectorize aligned face images and collect them as columns of a data matrix. After subtracting the mean face, compute principal components using the SVD. Project training and test faces onto a lower-dimensional subspace and classify them using nearest neighbors or a similarly transparent method.

## Suggested workflow
* **M1.** Select a dataset with subject labels and define a leakage-free train/test split. Normalize image sizes but preserve a record of preprocessing.
* **M2.** Implement centering, compact SVD, projection, and reconstruction. Display the mean face and leading eigenfaces.
* **M3.** Quantify explained variance and reconstruction error as functions of dimension k.
* **M4.** Implement a nearest-neighbor classifier in PCA coordinates and a pixel-space baseline.
* **M5.** Test sensitivity to k, lighting, occlusion, and training sample count. Use repeated splits if the dataset is small.
* **M6.** Analyze misclassifications and inspect whether leading components encode illumination, background, expression, or identity.

## Minimum experiments and questions
Do not choose k using the final test labels. Compare variance-retention rules with validation-based selection. Discuss why high explained variance need not imply high recognition accuracy.

**Possible extension:** compare classical PCA, randomized PCA, and a whitened representation.

## Mini-bibliography
* [1] M. Turk and A. Pentland, "Eigenfaces for Recognition," *Journal of Cognitive Neuroscience*, 3(1), 1991. doi:10.1162/jocn.1991.3.1.71.
* [2] I. T. Jolliffe and J. Cadima, "Principal Component Analysis: A Review and Recent Developments," *Philosophical Transactions A*, 374, 2016. doi: 10.1098/rsta.2015.0202.
* [3] L. N. Trefethen and D. Bau III, *Numerical Linear Algebra*, SIAM, 1997, Lectures 4-5.
* [4] G. Shakhnarovich and B. Moghaddam, "Face Recognition in Subspaces," in *Handbook of Face Recognition*, Springer, 2005.