import os
import random
import shutil

# Paths
IMAGE_DIR = "DATASET/all_images"
LABEL_DIR = "DATASET/all_labels"

TRAIN_IMG_DIR = "DATASET/train/images"
TRAIN_LBL_DIR = "DATASET/train/labels"

VALID_IMG_DIR = "DATASET/valid/images"
VALID_LBL_DIR = "DATASET/valid/labels"

# Create folders if they don't exist
os.makedirs(TRAIN_IMG_DIR, exist_ok=True)
os.makedirs(TRAIN_LBL_DIR, exist_ok=True)
os.makedirs(VALID_IMG_DIR, exist_ok=True)
os.makedirs(VALID_LBL_DIR, exist_ok=True)

# Get all images
images = [
    f for f in os.listdir(IMAGE_DIR)
    if f.lower().endswith((".jpg", ".jpeg", ".png"))
]

print(f"Total Images Found: {len(images)}")

# Shuffle images randomly
random.shuffle(images)

# 75% train, 25% valid
split_index = int(len(images) * 0.75)

train_images = images[:split_index]
valid_images = images[split_index:]

# Copy train files
for img in train_images:
    base_name = os.path.splitext(img)[0]
    label_file = base_name + ".txt"

    shutil.copy(
        os.path.join(IMAGE_DIR, img),
        os.path.join(TRAIN_IMG_DIR, img)
    )

    label_path = os.path.join(LABEL_DIR, label_file)
    if os.path.exists(label_path):
        shutil.copy(
            label_path,
            os.path.join(TRAIN_LBL_DIR, label_file)
        )

# Copy valid files
for img in valid_images:
    base_name = os.path.splitext(img)[0]
    label_file = base_name + ".txt"

    shutil.copy(
        os.path.join(IMAGE_DIR, img),
        os.path.join(VALID_IMG_DIR, img)
    )

    label_path = os.path.join(LABEL_DIR, label_file)
    if os.path.exists(label_path):
        shutil.copy(
            label_path,
            os.path.join(VALID_LBL_DIR, label_file)
        )

print(f"Train Images : {len(train_images)}")
print(f"Valid Images : {len(valid_images)}")
print("Dataset Split Completed Successfully!")