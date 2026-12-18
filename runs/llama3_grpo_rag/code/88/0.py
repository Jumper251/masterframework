import os
from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
from django.http import HttpResponse
from django.core.files.storage import default_storage
from django.core.exceptions import PermissionDenied
from django.http import HttpResponseBadRequest

def upload_file(request):
    if 'http' in request.method:
        return HttpResponseBadRequest("Invalid HTTP request")

    if 'file' not in request.POST:
        return HttpResponseBadRequest("Missing file")

    file = request.FILES['file']
    if not file.name:
        return HttpResponseBadRequest("File name is missing")

    if not file.content_type.startswith('image/'):
        return HttpResponseBadRequest("Invalid file type")

    if file.size > settings.MAX_UPLOAD_SIZE * 1024 * 1024:
        return HttpResponseBadRequest("File too large")

    upload_base_path = 'uploads/' + str(date.today().year)
    high_res_file_name = upload_base_path + '/HIGHRES_' + os.path.basename(file.name.replace(" ", "_"))
    low_res_file_name = upload_base_path + '/LOWRES_' + os.path.basename(file.name.replace(" ", "_"))

    if not os.path.exists(os.path.join(settings.MEDIA_ROOT, upload_base_path)):
        os.makedirs(os.path.join(settings.MEDIA_ROOT, upload_base_path))

    with default_storage.open(os.path.join(settings.MEDIA_ROOT, high_res_file_name), 'wb+') as destination:
        for chunk in file.chunks():
            destination.write(chunk)

    # TODO crop image
    original = Image.open(os.path.join(settings.MEDIA_ROOT, high_res_file_name))
    width, height = original.size
    diameter = math.sqrt(math.pow(width, 2) + math.pow(height, 2))
    width /= diameter
    height /= diameter
    width *= settings.IMAGE_SCALE
    height *= settings.IMAGE_SCALE
    cropped = original.resize((int(width), int(height)), PIL.Image.LANCZOS)
    cropped.save(os.path.join(settings.MEDIA_ROOT, low_res_file_name), 'JPEG')

    return HttpResponse("File uploaded successfully", 200)

def handle_file(request):
    #... (rest of the function remains the same)
