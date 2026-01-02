from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
from django.conf import settings
import os

from .ocr import ocr_image_to_text
from .keybert import extract_drug_keywords
from .drug_filter import filter_drug_keywords


def index(request):
    return render(request, 'core/index.html')


def upload_image(request):
    context = {}

    if request.method == 'POST' and request.FILES.get('image'):
        image = request.FILES['image']

        fs = FileSystemStorage(location=os.path.join(settings.BASE_DIR, 'media'))
        filename = fs.save(image.name, image)
        image_path = fs.path(filename)

        ocr_text = ocr_image_to_text(image_path)

        drugs_raw = extract_drug_keywords(ocr_text)
        
        drugs = filter_drug_keywords(drugs_raw)

        context = {
            'image_url': '/media/' + filename,
            'ocr_text': ocr_text,
            'drugs_raw': drugs_raw,
            'drugs': drugs
        }

    return render(request, 'core/index.html', context)
