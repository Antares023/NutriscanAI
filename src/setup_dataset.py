import os
import shutil
import numpy as np
from PIL import Image
from knowledge_base import CLASS_NAMES

DATA_DIR = r"E:\food-healthy\data"
TRAIN_DIR = os.path.join(DATA_DIR, "train")
VAL_DIR = os.path.join(DATA_DIR, "validation")

def clean_data_dir():
    """Removes existing data to avoid class mismatch."""
    if os.path.exists(DATA_DIR):
        print(f"Cleaning old data in {DATA_DIR}...")
        try:
            shutil.rmtree(DATA_DIR)
        except Exception as e:
            print(f"Error cleaning data: {e}. Please manually delete {DATA_DIR}")

def create_directory_structure():
    """Creates train/validation folders for each class."""
    for category in CLASS_NAMES:
        os.makedirs(os.path.join(TRAIN_DIR, category), exist_ok=True)
        os.makedirs(os.path.join(VAL_DIR, category), exist_ok=True)
        
    print(f"Directory structure created in {DATA_DIR}")

def create_dummy_data(num_images=10):
    """
    Generates dummy random images for each class.
    """
    print("Generating simulated data for testing...")
    for category in CLASS_NAMES:
        # Create train images
        for i in range(num_images):
            # Generate random colored noise
            img = Image.fromarray(np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8))
            img.save(os.path.join(TRAIN_DIR, category, f"{category}_train_{i}.jpg"))
            
        # Create validation images
        for i in range(max(1, num_images // 5)):
            img = Image.fromarray(np.random.randint(0, 255, (224, 224, 3), dtype=np.uint8))
            img.save(os.path.join(VAL_DIR, category, f"{category}_val_{i}.jpg"))
            
    print("Data generation complete.")

if __name__ == "__main__":
    clean_data_dir() # VERY IMPORTANT: Clean old food classes
    create_directory_structure()
    create_dummy_data(num_images=20)
