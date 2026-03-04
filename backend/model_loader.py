import os
import torch
import timm
from torchvision import transforms
from PIL import Image
from io import BytesIO

device = torch.device("cpu")

# Attempt to load a trained model from disk. If the file is missing or fails to
# load we set `model` to None so that `predict` can return a neutral result and
# the rest of the system can handle it gracefully.  Using a random ImageNet-
# pretrained model for predictions produces meaningless results, so we avoid
# that behavior.
model = None
model_loaded = False
model_path = "../model/forensight_model.pth"

try:
    if os.path.exists(model_path):
        model = timm.create_model("efficientnet_b0", pretrained=False, num_classes=2)
        model.load_state_dict(torch.load(model_path, map_location=device))
        model.to(device)
        model.eval()
        model_loaded = True
        print("Model loaded from disk.")
    else:
        print(f"Model file not found at {model_path}. Predictions will return neutral score.")
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    model_loaded = False

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

def predict(image_bytes):
    # if we failed to load a trained model just return neutral 50%
    global model_loaded
    if not model_loaded or model is None:
        print("Predict called but no model is loaded; returning 50.0")
        return 50.0

    try:
        image = Image.open(BytesIO(image_bytes)).convert("RGB")
        image = transform(image).unsqueeze(0).to(device)

        with torch.no_grad():
            outputs = model(image)
            probabilities = torch.softmax(outputs, dim=1)

        ai_probability = probabilities[0][1].item() * 100
        return round(ai_probability, 2)
    except Exception as e:
        print(f"Error in predict: {e}")
        return 50.0  # Return neutral score on error