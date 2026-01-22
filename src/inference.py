import tensorflow as tf
from tensorflow.keras.applications.mobilenet_v2 import MobileNetV2, preprocess_input, decode_predictions
from tensorflow.keras.preprocessing import image
import numpy as np
from PIL import Image
from knowledge_base import get_food_info

# Helper to cache model
_MODEL = None

def load_inference_model():
    global _MODEL
    if _MODEL is None:
        try:
            print("Loading MobileNetV2 (ImageNet)...")
            _MODEL = MobileNetV2(weights='imagenet')
            print("Model loaded successfully.")
        except Exception as e:
            print(f"Error loading model: {e}")
            return None
    return _MODEL

def predict_food(image_path):
    """
    Predicts the food class using ImageNet weights and returns formatted result.
    """
    model = load_inference_model()
    if model is None:
        return {"error": "Model initialization failed."}
    
    # Preprocess image for MobileNetV2
    try:
        img = Image.open(image_path).convert('RGB')
        img = img.resize((224, 224))
        img_array = image.img_to_array(img)
        img_array = np.expand_dims(img_array, axis=0) # Add batch dimension
        img_array = preprocess_input(img_array) # Specific to MobileNetV2
    except Exception as e:
        return {"error": f"Invalid image: {e}"}

    # Predict
    preds = model.predict(img_array)
    
    # Decode predictions (returns list of tuples (class_id, label, probability))
    # We take top 1
    decoded = decode_predictions(preds, top=1)[0][0]
    predicted_label = decoded[1] # e.g. 'cheeseburger'
    confidence = float(decoded[2])
    
    print(f"Detected: {predicted_label} ({confidence:.2f})")

    # Get Expert System Info
    # Pass lower case label
    kb_info = get_food_info(predicted_label.lower())
    
    return {
        "food_category": predicted_label,
        "confidence": confidence,
        "veg": kb_info["veg"],
        "carb": kb_info["carb"],
        "protein": kb_info["protein"],
        "is_healthy": kb_info["is_healthy"],
        "description": kb_info["description"]
    }

if __name__ == "__main__":
    # Test Block
    import sys
    if len(sys.argv) > 1:
        print(predict_food(sys.argv[1]))
    else:
        print("Usage: python inference.py <image_path>")
