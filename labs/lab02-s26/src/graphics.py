import numpy as np
import matplotlib.pyplot as plt
from matplotlib import patches
from PIL import Image
import os

script_dir = os.path.dirname(os.path.abspath(__file__))  # folder of graphics.py
image_path = os.path.join(script_dir, "eye.jpg")

img = Image.open(image_path).convert('L')

# --- Step 1: Load your image (replace with your file) ---
# Make sure it's grayscale (mode 'L')
img_array = np.array(img)

# --- Step 2: Define the zoomed region ---
# Change these to select the area of the eye to zoom
top, left = 50, 50
height, width = 10, 10
zoomed_section = img_array[top:top+height, left:left+width]

# --- Step 3: Display the original image with zoom rectangle ---
fig, ax = plt.subplots(1, 2, figsize=(10, 5))

# Original image
ax[0].imshow(img_array, cmap='gray')
ax[0].set_title('Original Image')
rect = patches.Rectangle((left, top), width, height, edgecolor='red', facecolor='none', linewidth=2)
ax[0].add_patch(rect)

# Zoomed-in image with pixel grid
ax[1].imshow(zoomed_section, cmap='gray', interpolation='nearest')
ax[1].set_title('Zoomed-in Pixels')

# Overlay grid and numbers
for i in range(zoomed_section.shape[0]):
    for j in range(zoomed_section.shape[1]):
        ax[1].text(j, i, str(zoomed_section[i, j]),
                   ha='center', va='center', color='red', fontsize=8)

plt.tight_layout()
plt.show()

# --- Step 4: Print the numeric array of zoomed section ---
print("Zoomed Section as NumPy Array:")
print(zoomed_section)