Farm Data Pipeline

Overview:

This project implements a simple data pipeline that processes farm-related environmental data and serves insights through an API. It simulates a real-world system that collects, processes, and exposes agricultural data for analysis.

Data Source:
Dataset: Crop Recommendation Dataset (Kaggle)
Features used: temperature, humidity, rainfall

The dataset was already clean with no missing values, so preprocessing mainly involved selecting relevant columns and creating derived features.

Approach:
1. Data Collection
Used a Kaggle dataset
Selected environmental parameters relevant to farming
2. Data Preprocessing
Extracted columns: temperature, humidity, rainfall
Created a new feature:
Soil moisture = rainfall × 0.5
3. Feature Engineering

Generated useful insights:

Soil moisture status (Low / Medium / High)
Temperature alerts
Humidity alerts
Comfort index based on environmental conditions
4. Pipeline Design

The pipeline is modular:
Preprocessing → Feature Engineering → Output

Processed data is stored in:
dataset/processed_data.csv

5. API Development
Built using Flask
Endpoint: /farm-insights
Returns processed data with insights in JSON format
System Design

In a real-world scenario:

Sensors collect environmental data from farms
Data is streamed continuously
Processing happens in real-time or batch pipelines
APIs serve insights to applications used by farmers
Dockerization

Build Docker image:
docker build -t farm-pipeline .

Run container:
docker run -p 5000:5000 farm-pipeline

Running Locally

Step 1: Run pipeline
python main.py

Step 2: Run API
python api/app.py

Step 3: Open in browser
http://127.0.0.1:5000/farm-insights

Challenges Faced
Structuring the pipeline in a modular way
Handling Python imports across folders
Simulating soil moisture from rainfall
Resolving Docker setup and networking issues
Tech Stack
Python
Pandas
Flask
Docker
Project Structure

farm-data-pipeline/
│
├── dataset/
│ ├── Crop_recommendation.csv
│ ├── processed_data.csv
│
├── source/
│ ├── init.py
│ ├── data_preprocessing.py
│ ├── feature_engineering.py
│ ├── pipeline.py
│
├── api/
│ └── app.py
│
├── main.py
├── requirements.txt
├── Dockerfile
├── README.md