import os
import torch
from PIL import Image
from transformers import ViTImageProcessor, ViTForImageClassification
import torch.nn.functional as F

# Constants
MODEL_PATH = 'c:/Users/Neten/OneDrive/Desktop/Academic/Year 4 Sem1/Computer_Vision/Project/model/'
CONFIDENCE_THRESHOLD = 0.90
DEVICE = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

class DeepfakeDetector:
    def __init__(self):
        self.model = ViTForImageClassification.from_pretrained(MODEL_PATH)
        self.processor = ViTImageProcessor.from_pretrained(MODEL_PATH)
        self.model.eval()
        self.model.to(DEVICE)
        
    @torch.no_grad()
    def predict_image(self, pil_image):
        # Ensure image is RGB
        if pil_image.mode != 'RGB':
            pil_image = pil_image.convert('RGB')
        
        # Preprocess image
        inputs = self.processor(images=pil_image, return_tensors="pt")
        inputs = {k: v.to(DEVICE) for k, v in inputs.items()}
        
        # Get model predictions
        outputs = self.model(**inputs)
        logits = outputs.logits
        probs = F.softmax(logits, dim=1)
        
        # Get prediction and confidence
        confidence, predicted = torch.max(probs, 1)
        confidence = confidence.item()
        predicted_label = self.model.config.id2label[predicted.item()]
        
        # Return result based on confidence threshold
        if confidence >= CONFIDENCE_THRESHOLD:
            return predicted_label, confidence
        return 'Uncertain', confidence

# Create a singleton instance
detector = DeepfakeDetector()