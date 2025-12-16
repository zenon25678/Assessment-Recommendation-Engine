import pandas as pd
import json
import os

try:
    if not os.path.exists('backend/data'):
        os.makedirs('backend/data')
    df = pd.read_excel('Gen_AI Dataset.xlsx')
    data = df.to_dict(orient='records')
    def clean(d):
        return {k: (v.isoformat() if hasattr(v, 'isoformat') else v) for k, v in d.items() if pd.notna(v)}
    cleaned = [clean(d) for d in data]
    with open('backend/data/shl_catalog.json', 'w', encoding='utf-8') as f:
        json.dump(cleaned, f, indent=2, default=str)
    print('Done')
except Exception as e:
    print(e)
