import matplotlib.pyplot as plt
from data_preprocessing import preprocess_data

df = preprocess_data()

plt.figure()
plt.hist(df["temperature"], bins=20)
plt.title("Temperature Distribution")
plt.xlabel("Temperature")
plt.ylabel("Frequency")
plt.show()


plt.figure()
plt.hist(df["humidity"], bins=20)
plt.title("Humidity Distribution")
plt.xlabel("Humidity")
plt.ylabel("Frequency")
plt.show()


plt.figure()
plt.hist(df["soil_moisture"], bins=20)
plt.title("Soil Moisture Distribution")
plt.xlabel("Soil Moisture")
plt.ylabel("Frequency")
plt.show()