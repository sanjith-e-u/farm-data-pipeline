from source.pipeline import run_pipeline

if __name__ == "__main__":
    run_pipeline(
        "dataset/Crop_recommendation.csv",
        "dataset/processed_data.csv"
    )