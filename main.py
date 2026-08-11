import pandas as pd #Data loadding  and Data Manipulation
import matplotlib.pyplot as plt #Data Visualization(Bar,Pie,Histo chart)
import seaborn as sns #Advanced Visualization
from sklearn.preprocessing import LabelEncoder #Convert Text into Number
from sklearn.model_selection import train_test_split #Splits data into training and testing sets
from sklearn.linear_model import LogisticRegression # Logidtic Regression for binary clasification (fraud/ Not fraud)
import joblib #Import library to save ML model

#Load Dataset
df = pd.read_csv("dataset/creditcard.csv")

#Fraud Vs Normal  Transaction 
fraud_count = df["is_fraud"].value_counts()

plt.figure(figsize  = (6,4))
plt.bar(fraud_count.index, fraud_count.values)

plt.title("Fraud Vs Normal Transactions")
plt.xlabel("Transaction Type")
plt.ylabel("Count")
plt.xticks([0,1],["Normal","Fraud"])

plt.show()



#pie Chart
plt.figure(figsize=(6,6))

plt.pie(
    fraud_count,
    labels=["Normal","Fraud"],
    autopct="%1.1f%%",
    startangle=90
    )

plt.title("Fraud vs Normal Transaction")
plt.show()


#Histogram of Transaction Amount
plt.figure(figsize=(8,5))

plt.hist(df["amount"], bins=20)

plt.title("Transaction Amount Distribution")
plt.xlabel("Transaction Amount")
plt.ylabel("Frequency")

plt.show()

#Correlation Heatmap

plt.figure(figsize=(10,6))

sns.heatmap(
    df.corr(numeric_only=True),
    annot=True,
    cmap="coolwarm",
    fmt=".2f"

)

plt.title("Correlation Heatmap")
plt.show()


#Check Categorical Columns

print("\nCategorical Columns:")
print(df.select_dtypes(include=["object"]).columns)

#Label Encoding

label_encoder = LabelEncoder()
df["merchant_category"] = label_encoder.fit_transform(df["merchant_category"])

print("\nEncoded Merchant Category:")
print(df["merchant_category"].head(10))

# Split Featurs and Target

x = df.drop("is_fraud", axis =1)
y = df["is_fraud"]

print("\nFeatures Shape:", x.shape)
print("Target Shape:", y.shape)


# Splits Dataset into  Training and Testing

X_train, X_test, y_train, y_test =train_test_split(
    x,y,
    test_size=0.2,
    random_state=42

)
print("\nTraining Data:", X_train.shape)
print("Testing Data:", X_test.shape)


#-------Logistic  Regression  Model---------------

#create logistic Regression Model
model = LogisticRegression(max_iter=1000)

#Train model using training data 

model.fit(X_train, y_train)

#Print success message after training
print("Model Trained Successfully!")

#Import Accuracy Function
from sklearn.metrics import accuracy_score

y_pred = model.predict(X_test) #Predict using 
accuracy = accuracy_score(y_test, y_pred)# Calcu;ateModel accuracy
print("Accuracy:", accuracy)


#Import classification reports function 
from sklearn.metrics import classification_report
report = classification_report(y_test, y_pred)#Generate classification reports
print("Classification Report")
print(report)



#Save Trained Model 
joblib.dump(model,"Fraud_detection_model.pk1")
print("Model Saved Successfully!")
















#show number of rows and columns
print("\nDataset Shape:, df.shape")

#show column names
print("\nColumns:")
print(df.columns)

#check missing values
print("\nMissing Value:")
print(df.isnull().sum())

#check Target Class Distribution (Fraud Vs Normal)
print("\nTarget Class Distribution (is_fraud):")
print(df['is_fraud'].value_counts())
print("\nPercentage distribution:")
print(df['is_fraud'].value_counts(normalize=True) *100)

#Check Dataset Shape
print("\nDataset Shape:")
print(df.shape)

# Dataset  Information 
print("\nDataset Information")
df.info()

#Statistical Summary 
print("\nStatistical Summary :")
print(df.describe())


#Check Dupplicates Value 
print("\nDuplicates Value:")
print(df.duplicated().sum())

#Check Data Type
print("\nData Types:")
print(df.dtypes)

