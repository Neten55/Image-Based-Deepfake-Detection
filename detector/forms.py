from django import forms

class ImageUploadForm(forms.Form):
    image = forms.ImageField(
        widget=forms.FileInput(
            attrs={
                'class': 'form-control',
                'accept': 'image/*',
                'id': 'imageInput'
            }
        )
    )
    
    def clean_image(self):
        image = self.cleaned_data.get('image')
        if image:
            if image.size > 10485760:  # 10MB
                raise forms.ValidationError("Image file too large (>10MB)")
            if not image.content_type.startswith('image/'):
                raise forms.ValidationError("File type is not supported")
        return image