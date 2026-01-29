import joblib
import os
from django.conf import settings

MODEL_PATH = os.path.join(
    settings.BASE_DIR,
    'predictor',
    'model',
    'iris_model.pkl'
)

model = joblib.load(MODEL_PATH)
