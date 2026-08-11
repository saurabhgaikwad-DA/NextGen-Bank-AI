
import pandas as pd #data loading and data manipulating.
import matplotlib.pyplot as plt #Data Visualization (Bar,Pie, Histo chart)
import seaborn as sns #Advanced statistical Visualization(Heatmap)

df = pd.read_csv("dataset/creditcard.csv")

fraud_count = df['is_fraud'].value_counts()
print(fraud_count)


import matplotlib.pyplot as plt 
fraud_count = df['is_fraud'].value_counts()


#plt.bar(['Normal','Fraud'], fraud_count)
#plt.title("Fraud vs Normal Transaction")
#plt.xlabel("Transaction Type")
#plt.ylabel("Count")

#plt.show()


import pandas as pd 
import matplotlib.pyplot as plt

#load Dataset 

df = pd.read_csv("dataset/creditcard.csv")

#Count Fraud and Normal Transaction.
fraud_count = df['is_fraud'].value_counts()

#Create Bar Chart 
plt.title(["Normal" ,"fraud"],fraud_count)

#Chart Title
plt.title("Fraud vs Normal Transactions")

# X-axis Name 
plt.xlabel("Transaction Type")

# Y-axis Name
plt.ylabel("Number of Transactions")

#Display Graph
plt.show()

#Create a new figure (graph window)
# figsize =(6,6) width= 6 inches  Height=6 inches 
plt.figure(figsize=(6,6))

#Create Pie Chart 
plt.pie(
    fraud_count,
    labels=["Normal","Fraud"],
    autopct="%1.1f%%",
    startangle=90

)

#Title for Chart
plt.title("Fraud Percentage")
plt.show()
