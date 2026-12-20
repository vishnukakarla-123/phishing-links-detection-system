import json
from urllib.parse import urlparse

import numpy as np
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .apps import ScannerConfig
from .utility import main as extract_features

NO_CACHE_HEADERS = {'Cache-Control': 'no-cache, no-store, must-revalidate'}

SAFE_DOMAINS = {
    'google.com', 'youtube.com', 'microsoft.com', 'apple.com',
    'amazon.com', 'facebook.com', 'twitter.com', 'instagram.com',
    'linkedin.com', 'github.com', 'wikipedia.org', 'netflix.com',
    'reddit.com', 'yahoo.com', 'bing.com', 'stackoverflow.com',
    'whatsapp.com', 'zoom.us', 'dropbox.com', 'spotify.com',
    'onrender.com', 'render.com', 'url-shield-psms.onrender.com',
}


def _render_no_cache(request, template_name):
    response = render(request, template_name)
    for key, value in NO_CACHE_HEADERS.items():
        response[key] = value
    return response


def index_page(request):
    return _render_no_cache(request, 'scanner/index.html')


def login_page(request):
    return _render_no_cache(request, 'scanner/login.html')


def reset_password_page(request):
    return _render_no_cache(request, 'scanner/reset-password.html')


@csrf_exempt
@require_POST
def classify_url(request):
    try:
        payload = json.loads(request.body.decode('utf-8'))
        url = payload.get('url', '')
    except (json.JSONDecodeError, UnicodeDecodeError):
        return JsonResponse({'detail': 'Invalid JSON payload'}, status=400)

    if not isinstance(url, str) or not url:
        return JsonResponse({'detail': 'Field "url" is required'}, status=422)

    try:
        hostname = urlparse(url).hostname or ''
        hostname = hostname.replace('www.', '')
        if hostname in SAFE_DOMAINS:
            return JsonResponse({'url': url, 'classification': 'SAFE'})
    except Exception as e:
        print(f'Whitelist error: {e}')

    features = np.array(extract_features(url)).reshape((1, -1))
    prediction = ScannerConfig.model.predict(features)
    categories = {0: 'SAFE', 1: 'MALICIOUS'}
    result = categories.get(int(prediction[0]), 'Unknown')
    return JsonResponse({'url': url, 'classification': result})
