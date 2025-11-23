import numpy as np 
from sklearn.cluster import KMeans

# Implement K-means as a way to categorize the FICO scores into number of buckets (k) selected by a user
def kmeans_quantizer(scores,K):
    X = np.array(scores).reshape(-1,1)
    model = KMeans(n_clusters=K,n_init=20)
    labels = model.fit_predict(X)
    centroids = sorted(model.cluster_centers_.flatten())
    order=np.argsort(model.cluster_centers_.flatten())
    label_map = {old:new for new,old in enumerate(order)}

    # Label clusters in the order of the centroid values
    quantized_labels = [label_map[l] for l in labels]
    return centroids, quantized_labels