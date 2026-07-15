import pandas as pd
import xgboost as xgb
from pathlib import Path

infile = Path('app/data/train_features.csv')
model_out = Path('app/models/model.xgb')
model_out.parent.mkdir(parents=True, exist_ok=True)

if not infile.exists():
    raise RuntimeError('Run preprocess first to generate train_features.csv')

df = pd.read_csv(infile)
X = df.drop(columns=['target'])
y = df['target']
model = xgb.XGBClassifier(n_estimators=100, max_depth=4, use_label_encoder=False, eval_metric='logloss')
model.fit(X, y)
model.get_booster().save_model(str(model_out))
print('Model saved to', model_out)
