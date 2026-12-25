import pandas as pd;
import pickle;
from sklearn.model_selection import train_test_split;
#refer https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVR.html documentation in google search.
from sklearn.svm import SVR;
from sklearn.metrics import r2_score;
from sklearn.preprocessing import StandardScaler;


dataset = pd.read_csv("Week3-Machine-Learning-Regression/Support Vector Machine/50_Startups.csv");

#it contains some categorical data we need to use nominal data for one hot encoding for multiple column expansion.
#dataset = pd.get_dummies(dataset).astype(int);
dataset = pd.get_dummies(dataset,drop_first=True).astype(int);

#extracting the input values from dataset.
independent = dataset[["R&D Spend","Administration","Marketing Spend","State_Florida","State_New York"]];

#extracting the output values from dataset.
dependent = dataset[["Profit"]]

#Output.
x_train,x_test,y_train,y_test = train_test_split(independent,dependent,test_size=0.30,random_state=0);

#Standardization.
standardscaler = StandardScaler()
x_train = standardscaler.fit_transform(x_train);
x_test = standardscaler.transform(x_test);

#import SVM algorithm.
regressor = SVR(kernel="rbf",C=1000);

regressor.fit(x_train,y_train);

#Prediction.
y_pred = regressor.predict(x_test);

#R_Score.
r_score = r2_score(y_test,y_pred);

print(r_score);

#Save Model File Path.
filename = "Week3-Machine-Learning-Regression/Support Vector Machine/finalised_model_Support_Vector_Machine.sav";

#Save model as file.
pickle.dump(regressor,open(filename,"wb"));

#load model for testing.
load_model = pickle.load(open(filename,'rb'));

result = load_model.predict([[1300,1400,1500,1,0]]);

print(result);