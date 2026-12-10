from sklearn.decomposition import PCA
import numpy as np

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X)

print(np.linalg.norm(X_pca[4]))