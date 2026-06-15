import numpy as np
import cv2
from sklearn.cluster import KMeans

def kmeans_enhance(image, k=3):
    h, w, c = image.shape

    # reshape image → pixels
    pixels = image.reshape(-1, 3)

    # apply KMeans
    kmeans = KMeans(n_clusters=k, random_state=42)
    labels = kmeans.fit_predict(pixels)

    clustered = labels.reshape(h, w)

    enhanced = image.copy()

    # adjust brightness per cluster
    for i in range(k):
        mask = (clustered == i)
        cluster_pixels = image[mask]

        if len(cluster_pixels) == 0:
            continue

        brightness = np.mean(cluster_pixels)

        if brightness < 0.4:
            enhanced[mask] = np.clip(image[mask] * 1.8, 0, 1)
        elif brightness < 0.7:
            enhanced[mask] = np.clip(image[mask] * 1.2, 0, 1)
        else:
            enhanced[mask] = image[mask]

    return enhanced


def preprocess_image(path):
    img = cv2.imread(path)
    img = cv2.resize(img, (256, 256))
    img = img / 255.0

    # apply KMeans enhancement
    img = kmeans_enhance(img)

    return img