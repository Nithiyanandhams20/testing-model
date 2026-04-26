"""
train_save_model.py
===================
Run this script ONCE locally before deploying to Vercel.
It trains the ML ensemble model and saves it to models/risk_model_cache.joblib.

Vercel's serverless functions have a 10-60 second timeout, which is not enough
to train 3 ML models on 100K records every cold start. By pre-training and
bundling the cache file, Vercel loads the model in ~1 second instead.

Usage:
    python train_save_model.py

The generated file  models/risk_model_cache.joblib  must be committed and
pushed along with your code so Vercel includes it in the deployment.
"""

import os
import sys

# Make sure we run from the project root
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, '.')

from models.risk_model import RiskModel

DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')

print("=" * 60)
print("DiabetesMeal AI — Pre-training ML Model for Vercel")
print("=" * 60)
print(f"Data directory: {DATA_DIR}")
print()

model = RiskModel(data_dir=DATA_DIR)
model.train()   # will train from scratch and auto-save the cache

cache_path = os.path.join('models', 'risk_model_cache.joblib')
if os.path.exists(cache_path):
    size_mb = os.path.getsize(cache_path) / (1024 * 1024)
    print()
    print(f"✅ Done!  Cache saved to: {cache_path}  ({size_mb:.1f} MB)")
    print()
    print("Next steps:")
    print("  1. git add models/risk_model_cache.joblib")
    print("  2. git commit -m 'Add pre-trained model cache for Vercel'")
    print("  3. git push  →  then deploy on vercel.com")
else:
    print("❌ Cache file was not created. Check errors above.")
    sys.exit(1)
