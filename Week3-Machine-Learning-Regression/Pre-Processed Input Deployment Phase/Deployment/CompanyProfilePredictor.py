import pandas as pd;
from sklearn.model_selection import train_test_split;
from sklearn.preprocessing import StandardScaler;
import pickle;


dataset = pd.read_csv("Week3-Machine-Learning-Regression/Pre-Processed Input Deployment Phase/50_Startups.csv");

#it contains some categorical data we need to use nominal data for one hot encoding for multiple column expansion.
#dataset = pd.get_dummies(dataset).astype(int);
dataset =pd.get_dummies(dataset,drop_first=True).astype(int);

#extracting the input values from dataset.
independent = dataset[["R&D Spend","Administration","Marketing Spend","State_Florida","State_New York"]];


#extracting the output values from dataset.
dependent = dataset[["Profit"]];


#Output.
x_train,x_test,y_train,y_test = train_test_split(independent,dependent,test_size=0.30,random_state=0);


#Standardization.
standardscaler = StandardScaler();
x_train = standardscaler.fit_transform(x_train);
x_test = standardscaler.transform(x_test);

filename = "Week3-Machine-Learning-Regression/Pre-Processed Input Deployment Phase/finalised_model_SVM-PreInput.sav";

#Convert the input values of x to preInput values for prediction.
preInput = standardscaler.transform([[1300,1400,1500,1,0]]);

print(preInput);

#load model for testing.
load_model = pickle.load(open(filename,'rb'));

result = load_model.predict(preInput);

print(result);