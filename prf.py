import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("residential_energy_usage.csv")
plt.figure(figsize=(14,5))
plt.plot(df["Date"],df["Appliance_Usage_kWh"],color="Blue")
plt.title('Energy consumption trend')
plt.xlabel('Date')
plt.ylabel('Enegry usage')
plt.grid(True)

plt.show()

# ----------------------------------------------------------
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("residential_energy_usage.csv")

#by using sliding 
df["7_day_avg"] = df["Appliance_Usage_kWh"].rolling(window=7).mean()

print(df.tail())

plt.figure(figsize=(14,5))
plt.plot(df["Date"],df["Appliance_Usage_kWh"],label="Daily usage",color="Blue")
plt.plot(df["Date"],df["7_day_avg"],label="Weekly avg",color="Red")
plt.title('Energy consumption trend')
plt.xlabel('Date')
plt.ylabel('Enegry usage')
plt.grid(True)
plt.legend()
plt.show()
# ----------------------------------------------------

🗓️ Date Formatting Codes:
%a → Short weekday name (Mon, Tue, ...)

%A → Full weekday name (Monday, Tuesday, ...)

%b %d (%a) → Example: Aug 01 (Thu)

 
# source code

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Load the dataset
df = pd.read_csv("residential_energy_usage.csv")

# Convert Date column to datetime
df["Date"] = pd.to_datetime(df["Date"])

# Calculate 7-day rolling average
df["7_day_avg"] = df["Appliance_Usage_kWh"].rolling(window=7).mean()

# Plot
plt.figure(figsize=(14, 5))
plt.plot(df["Date"], df["Appliance_Usage_kWh"], label="Daily usage", color="blue")
plt.plot(df["Date"], df["7_day_avg"], label="Weekly avg", color="red")

plt.title('Energy Consumption Trend')
plt.xlabel('Date (Weekday)')
plt.ylabel('Energy Usage (kWh)')

# ✅ Set weekday format for x-axis
plt.gca().xaxis.set_major_formatter(mdates.DateFormatter('%a'))  # %a = Mon, Tue, Wed, etc.

# Optional: control tick frequency (every 1 or 2 days)
plt.gca().xaxis.set_major_locator(mdates.DayLocator(interval=1))

plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()

# ------------------------------------------------------------------------------------------
#slicing technqiue or u can also use filtered for filtering the data
print(df[df["Appliance_Usage_kWh"]>19.0])
import pandas as pd
import matplotlib.pyplot as plt
df=pd.read_csv("residential_energy_usage.csv")
print(df[df["Appliance_Usage_kWh"]>19.0])

# or
plt.figure(figsize=(14,5))
plt.plot(filtered_df["Date"], filtered_df["Appliance_Usage_kWh"], label="Filtered usage", color="purple")
plt.title("Filtered Energy Usage")
plt.xlabel("Date")
plt.ylabel("Usage (kWh)")
plt.grid(True)
plt.legend()
plt.show()
# --------------------------------------------
simplelinerregession accepts 1 i/p and one  o/p
multilinearregression accepts multi inputs and multiple o/p
#  What is Linear Regression?
# Linear Regression is a supervised machine learning algorithm used to predict a continuous value based 
# on one or more input features.
# ----------------------------- 
# modeltraining
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("residential_energy_usage.csv", parse_dates=["Date"])

# Drop missing values (due to rolling average)
# df = df.dropna()

# Feature: Day of the year (numerical representation of date) its in 2d
df["DayOfYear"] = df["Date"].dt.dayofyear

# Input (X) and Target (y)
X = df[["DayOfYear"]]  # Must be 2D
y = df["Appliance_Usage_kWh"]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train model
ml = LinearRegression()
ml.fit(X_train, y_train)

# Predict
prd = ml.predict(X_test)
print(prd)

# # Evaluation
# mse = mean_squared_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)
# print(f"Mean Squared Error: {mse:.2f}")
# print(f"R² Score: {r2:.2f}")

# # Plot: Actual vs Predicted
# plt.figure(figsize=(14,5))
# plt.scatter(X_test, y_test, color='blue', label='Actual')
# plt.plot(X_test, y_pred, color='red', label='Predicted (Linear Regression)')
# plt.title('Energy Usage Prediction using Linear Regression')
# plt.xlabel('Day of Year')
# plt.ylabel('Appliance Usage (kWh)')
# plt.grid(True)
# plt.legend()
# plt.show()
# ----------------------------------------------------
# plotting graph betwwen predictiedvalue and x_test
import matplotlib.pyplot as plt

plt.figure(figsize=(14, 5))
plt.scatter(X_test, y_test, color='lightblue', label='Actual')
plt.plot(X_test, y_pred, color='red', linewidth=2, label='Predicted')

plt.title('Predicted Energy Usage vs Day of Year')
plt.xlabel('Day of Year')
plt.ylabel('Appliance Usage (kWh)')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()
# -----------------------------------------------------------------
# You're trying to create a new data point for prediction using your trained Linear Regression model 
Syntax
# new_date=pd.to_datetime("2025-08-01")
# new_usage=15.9

Explanation:
# 🔸 pd.to_datetime("2025-08-01")
# Converts the string "2025-08-01" into a Timestamp object (datetime).

# This is important because your model likely uses dayofyear (like 213 for August 1st) as input.

# You need to convert the new_date into a numerical feature before passing it to the model.

# updating your dataset
source Code

import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("residential_energy_usage.csv", parse_dates=["Date"])

# Add new row
new_date = pd.to_datetime("2025-08-01")
new_usage = 15.9

# Fix 1: Correct variable name & comma
new_row = pd.DataFrame({
    "Date": [new_date],
    "Appliance_Usage_kWh": [new_usage]
})

# Concatenate
df_upd = pd.concat([df, new_row], ignore_index=True)

# Fix 2: Save updated DataFrame correctly
df_upd.to_csv("residential_energy_usage.csv", index=False)
# ----------------------------------------------------------------------------------------------------------------------
# days in dtaset
# 
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("residential_energy_usage.csv", parse_dates=["Date"])

df["Days"]=df["Date"].dt.day_name()

print(df.head())

# plotting boxplot
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score

# Load dataset
df = pd.read_csv("residential_energy_usage.csv", parse_dates=["Date"])

df["Days"]=df["Date"].dt.day_name()

plt.figure(figsize=(14,5))
plt.bar(df["Days"],df["Appliance_Usage_kWh"])
plt.show()
# --------------------------------------------------------
# 3inputs from the user and saving in our database

import pandas as pd

# Step 1: Load the dataset
df = pd.read_csv("residential_energy_usage.csv", parse_dates=["Date"])

# Step 2: Ask user to input 3 records in one go (date, usage)
print("Enter 3 new records in the format: YYYY-MM-DD,usage")
print("Example: 2025-08-01,15.9")

records = []
for i in range(3):
    record = input(f"Enter record #{i+1}: ")
    date_str, usage_str = record.split(",")
    date = pd.to_datetime(date_str.strip())
    usage = float(usage_str.strip())
    records.append((date, usage))

# Step 3: Create new DataFrame from the inputs
new_data = pd.DataFrame(records, columns=["Date", "Appliance_Usage_kWh"])

# Step 4: Append to original DataFrame
df = pd.concat([df, new_data], ignore_index=True)

# Step 5: Extract 'Days' column
df["Days"] = df["Date"].dt.day_name()

# Step 6: Save updated DataFrame back to the CSV file
df.to_csv("residential_energy_usage.csv", index=False)

# Step 7: Confirm it's updated
print("\n✅ Updated and saved to residential_energy_usage.csv")
print(df.tail(10))


# -------------------------------------------------------------------------------------------------------------
# predicting the next 7 days
# import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split

df=pd.read_csv("residential_energy_usage.csv",parse_dates=["Date"])

df["7Days_Avg"]=df["Appliance_Usage_kWh"].rolling(window=7).mean()
#df["Day_name"]=df["Date"].dt.day_name()

df["dates"]=df["Date"].dt.dayofyear

x=df[["dates"]]
y=df["Appliance_Usage_kWh"]

x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.2)
  
ml=LinearRegression()
ml.fit(x_train,y_train)

dates=pd.DataFrame({"dates":list(range(214,221))})

prd=ml.predict(dates)

print(prd)
