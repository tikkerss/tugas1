import cv2
import numpy as np
from matplotlib import pyplot as plt


# ======================
# HISTOGRAM
# ======================
def histogram(img):
    hist = np.zeros(256, dtype=int)
    for i in range(img.shape[0]):
        for j in range(img.shape[1]):
            hist[img[i, j]] += 1
    return hist


# ======================
# HIST MATCH
# ======================
def hist_match(src, ref):
    h_src = histogram(src)
    h_ref = histogram(ref)

    cdf_src = np.cumsum(h_src) / src.size
    cdf_ref = np.cumsum(h_ref) / ref.size

    lut = np.zeros(256, dtype=np.uint8)

    j = 0
    for i in range(256):
        while j < 255 and cdf_ref[j] < cdf_src[i]:
            j += 1
        lut[i] = j

    return lut[src]


# ======================
# GAUSSIAN FILTER
# ======================
def gaussian(img):
    kernel = np.array([[1,2,1],
                       [2,4,2],
                       [1,2,1]]) / 16

    pad = np.pad(img, 1, mode='edge')
    h, w = img.shape
    out = np.zeros_like(img)

    for i in range(h):
        for j in range(w):
            window = pad[i:i+3, j:j+3]
            out[i,j] = np.sum(window * kernel)

    return out.astype(np.uint8)


# ======================
# MEDIAN FILTER
# ======================
def median(img):
    pad = np.pad(img, 1, mode='edge')
    h, w = img.shape
    out = np.zeros_like(img)

    for i in range(h):
        for j in range(w):
            out[i,j] = np.median(pad[i:i+3, j:j+3])

    return out.astype(np.uint8)


# ======================
# SHARPEN
# ======================
def sharpen(img):
    # --- Unsharp ---
    blur = gaussian(img)
    mask = img.astype(np.int16) - blur.astype(np.int16)

    # --- Laplacian ---
    kernel = np.array([
        [0, -1, 0],
        [-1, 4, -1],
        [0, -1, 0]
    ])

    pad = np.pad(img, 1, mode='edge')
    h, w = img.shape
    lap = np.zeros_like(img, dtype=np.int16)

    for i in range(h):
        for j in range(w):
            lap[i,j] = np.sum(pad[i:i+3, j:j+3] * kernel)

    # --- Combine ---
    result = img.astype(np.int16) + 0.3 * mask + 0.3 * lap

    return np.clip(result, 0, 255).astype(np.uint8)


# ======================
# PROCESS PER CHANNEL
# ======================
def process(img, func):
    b,g,r = cv2.split(img)
    return cv2.merge([func(b), func(g), func(r)])


# ======================
# MATCH COLOR
# ======================
def match_color(src, ref):
    b1,g1,r1 = cv2.split(src)
    b2,g2,r2 = cv2.split(ref)

    return cv2.merge([
        hist_match(b1,b2),
        hist_match(g1,g2),
        hist_match(r1,r2)
    ])


# ======================
# MAIN
# ======================
img = cv2.imread("input/test_image_lena_noisy.png")
ref = cv2.imread("input/test_image_lena_ori.png")

# pipeline
layer1 = process(img, median)
layer2 = process(layer1, median)
layer3 = process(layer2, gaussian)
layer4 = match_color(layer3, ref)
layer5 = process(layer4, gaussian)
layer6 = process(layer5, sharpen)


# ======================
# DISPLAY IMAGE
# ======================
cv2.imshow("Original", img)
cv2.imshow("Result", layer6)


# ======================
# HISTOGRAM
# ======================
plt.figure(figsize=(10,5))

# sebelum
plt.subplot(1,2,1)
plt.title("Histogram Before")
gray_before = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
plt.bar(np.arange(256), histogram(gray_before))

# sesudah
plt.subplot(1,2,2)
plt.title("Histogram After")
gray_after = cv2.cvtColor(layer6, cv2.COLOR_BGR2GRAY)
plt.bar(np.arange(256), histogram(gray_after))

plt.tight_layout()
plt.show()

output = "hasil.png"
saved = cv2.imwrite(output, layer6)


# ======================
# EXIT
# ======================
cv2.waitKey(0)
cv2.destroyAllWindows()