import pandas as pd

def build_features(input_csv: str, out_csv: str):
    df = pd.read_csv(input_csv)
    df['temp_c'] = 15 + (df['lat'] % 10)
    df['wind_mps'] = 3 + (df['lon'] % 5)
    df['rain_1h'] = 0.0
    df['pressure'] = 1013
    df['target'] = (df['temp_c'] > 10).astype(int)
    df[['temp_c','wind_mps','rain_1h','pressure','target']].to_csv(out_csv, index=False)

if __name__ == '__main__':
    build_features('app/data/sample_spots.csv', 'app/data/train_features.csv')
    print('train_features.csv created')
