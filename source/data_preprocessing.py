import pandas as pd  

def preprocess_data(input_path):

    df = pd.read_csv(input_path)  

    df = df[["temperature", "humidity", "rainfall"]]  
    
    df["soil_moisture"] = df["rainfall"] * 0.5
    
    return df