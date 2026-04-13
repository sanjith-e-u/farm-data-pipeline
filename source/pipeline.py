from source.data_preprocessing import preprocess_data
from source.feature_engineering import add_features
def run_pipeline(input_path, output_path):
    df = preprocess_data(input_path)

    df = add_features(df)

    df.to_csv(output_path, index=False)

    return df


if __name__ == "__main__":
    df = run_pipeline(
        "dataset/Crop_recommendation.csv",
        "dataset/processed_data.csv"
    )
    print(df.head())