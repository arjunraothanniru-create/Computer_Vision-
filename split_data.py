import os
import random
import shutil

# Paths
images_dir = "data/images"
labels_dir = "data/annotations"

train_img_dir = "dataset/train/images"
train_lbl_dir = "dataset/train/labels"

valid_img_dir = "dataset/valid/images"
valid_lbl_dir = "dataset/valid/labels"

# Get image files
images = [f for f in os.listdir(images_dir) if f.endswith(".jpg")]

# Shuffle
random.shuffle(images)

# 80-20 split
split_idx = int(len(images) * 0.8)

train_images = images[:split_idx]
valid_images = images[split_idx:]

# Copy train files
for img in train_images:
    shutil.copy(os.path.join(images_dir, img),
                os.path.join(train_img_dir, img))

    label = img.replace(".jpg", ".txt")

    shutil.copy(os.path.join(labels_dir, label),
                os.path.join(train_lbl_dir, label))

# Copy valid files
for img in valid_images:
    shutil.copy(os.path.join(images_dir, img),
                os.path.join(valid_img_dir, img))

    label = img.replace(".jpg", ".txt")

    shutil.copy(os.path.join(labels_dir, label),
                os.path.join(valid_lbl_dir, label))

print("Dataset split completed!")
print(f"Train Images: {len(train_images)}")
print(f"Valid Images: {len(valid_images)}")