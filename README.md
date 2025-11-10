# Deepfake Detection Web App

This Django application integrates a trained Vision Transformer (ViT) model for deepfake detection. It provides a web interface for users to upload images and receive predictions with confidence scores.

Features
- ViT model inference using PyTorch and Transformers
- 90% confidence threshold for definitive predictions
- Responsive UI using Bootstrap
- Static file organization for images, CSS, and JS

Installation
1. Create and activate a Python virtual environment.
2. Install dependencies:
   pip install -r requirements.txt
3. Place your model files in the `model/` directory alongside this project (model.safetensors and preprocessor_config.json).
4. Add your institute logo and background image to `static/images/` (logo.png and background.jpg).
5. Run migrations:
   python manage.py migrate
6. Start the development server:
   python manage.py runserver

Usage
- Open the site at http://127.0.0.1:8000/
- Upload an image to see prediction results

Maintenance
- Cleanup old uploaded images (safe dry-run available):
   - Dry-run (show files that would be removed):
      ```bash
      python manage.py cleanup_uploads --dry-run --days 30
      ```
   - Remove files older than N days (for example 30 days):
      ```bash
      python manage.py cleanup_uploads --days 30
      ```

Notes
- The model files are large and not included in this repository.
- For production, set DEBUG=False and configure ALLOWED_HOSTS and static/media serving.

Credits
- Vision Transformer model trained for deepfake detection

License
MIT
