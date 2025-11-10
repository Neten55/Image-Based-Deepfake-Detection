import io
import os
from django.shortcuts import render, redirect
from django.conf import settings
from django.core.management import call_command
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from PIL import Image
from .forms import ImageUploadForm
from .model_loader import detector

def home_view(request):
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            # Get the uploaded image
            image_file = request.FILES['image']
            
            # Create uploads directory if it doesn't exist
            upload_dir = os.path.join(settings.MEDIA_ROOT, 'uploads')
            os.makedirs(upload_dir, exist_ok=True)
            
            # Save the image
            image_path = os.path.join(upload_dir, image_file.name)
            with open(image_path, 'wb+') as destination:
                for chunk in image_file.chunks():
                    destination.write(chunk)
            
            try:
                # Process the image
                with Image.open(image_path) as img:
                    prediction, confidence = detector.predict_image(img)
                
                # Prepare the result context
                context = {
                    'form': form,
                    'prediction': prediction,
                    'confidence': round(confidence * 100, 2),
                    'image_url': os.path.join(settings.MEDIA_URL, 'uploads', image_file.name)
                }
                return render(request, 'detector/home.html', context)
            
            except Exception as e:
                form.add_error(None, f"Error processing image: {str(e)}")
    else:
        form = ImageUploadForm()
    
    return render(request, 'detector/home.html', {'form': form})

def about_view(request):
    return render(request, 'detector/about.html')


@staff_member_required
def admin_cleanup_view(request):
    """Admin view to run cleanup_uploads management command.

    GET: show form
    POST: run command and display output
    """
    result = None
    if request.method == 'POST':
        days = request.POST.get('days')
        dry_run = request.POST.get('dry_run') == 'on'

        # Build args
        kwargs = {}
        if days:
            try:
                kwargs['days'] = int(days)
            except ValueError:
                kwargs['days'] = None
        if dry_run:
            kwargs['dry_run'] = True

        buf = io.StringIO()
        try:
            call_command('cleanup_uploads', **kwargs, stdout=buf)
            result = buf.getvalue()
        except Exception as e:
            result = f'Error running cleanup: {e}'
        finally:
            buf.close()

    return render(request, 'detector/admin_cleanup.html', {'result': result})