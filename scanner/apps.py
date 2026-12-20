import os
import joblib
from django.apps import AppConfig
from django.conf import settings


class ScannerConfig(AppConfig):
    name = 'scanner'
    model = None

    def ready(self):
        if ScannerConfig.model is None:
            model_path = os.path.join(settings.BASE_DIR, 'model.pkl')
            if not os.path.exists(model_path):
                raise RuntimeError('model.pkl not found!')
            ScannerConfig.model = joblib.load(model_path)
            print(f'Model loaded! Expected features: {ScannerConfig.model.n_features_in_}')
