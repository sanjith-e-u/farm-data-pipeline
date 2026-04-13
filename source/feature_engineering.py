def add_features(df):

    df = df.copy()

    def moisture_status(x):
        if x < 30:
            return "Low"
        elif x < 60:
            return "Medium"
        else:
            return "High"

    df["moisture_status"] = df["soil_moisture"].apply(moisture_status)

    df["temp_alert"] = df["temperature"].apply(
        lambda x: "High Temp" if x > 35 else "Normal"
    )

    df["humidity_alert"] = df["humidity"].apply(
        lambda x: "Low Humidity" if x < 40 else "Normal"
    )

    df["comfort_index"] = df.apply(
    lambda row: "Comfortable"
    if 20 <= row["temperature"] <= 30 and 40 <= row["humidity"] <= 80
    else "Uncomfortable",
    axis=1
    )

    return df