import os
import tensorflow as tf
from tensorflow.keras.preprocessing.image import ImageDataGenerator
from model import create_model
from knowledge_base import CLASS_NAMES

# Config
BATCH_SIZE = 32
IMG_SIZE = (224, 224)
EPOCHS = 5
DATA_DIR = r"E:\food-healthy\data"
TRAIN_DIR = os.path.join(DATA_DIR, "train")
VAL_DIR = os.path.join(DATA_DIR, "validation")
MODEL_SAVE_PATH = r"E:\food-healthy\food_model.h5"

def train():
    print("Setting up data generators...")
    # Data Augmentation for training
    train_datagen = ImageDataGenerator(
        rescale=1./255,
        rotation_range=20,
        width_shift_range=0.2,
        height_shift_range=0.2,
        horizontal_flip=True,
        fill_mode='nearest'
    )
    
    val_datagen = ImageDataGenerator(rescale=1./255)
    
    train_generator = train_datagen.flow_from_directory(
        TRAIN_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        classes=CLASS_NAMES
    )
    
    validation_generator = val_datagen.flow_from_directory(
        VAL_DIR,
        target_size=IMG_SIZE,
        batch_size=BATCH_SIZE,
        class_mode='categorical',
        classes=CLASS_NAMES # Ensure order matches knowledge base
    )
    
    print(f"Classes: {list(train_generator.class_indices.keys())}")
    
    # Model Setup
    model = create_model(num_classes=len(CLASS_NAMES))
    model.summary()
    
    # Train
    print("Starting training...")
    history = model.fit(
        train_generator,
        epochs=EPOCHS,
        validation_data=validation_generator,
        steps_per_epoch=max(1, train_generator.samples // BATCH_SIZE),
        validation_steps=max(1, validation_generator.samples // BATCH_SIZE)
    )
    
    # Save
    model.save(MODEL_SAVE_PATH)
    print(f"Model saved to {MODEL_SAVE_PATH}")
    
if __name__ == "__main__":
    train()
