import pandas as pd;
from sklearn.model_selection import train_test_split;
from sklearn.ensemble import AdaBoostRegressor;
from sklearn.metrics import r2_score;

dataset = pd.read_csv("Week3-Machine-Learning-Regression/Boosting Regression/insurance_pre.csv");

#it contains some categorical data we need to use nominal data for one hot encoding for multiple column expansion.
#dataset = pd.get_dummies(dataset).astype(int);
dataset = pd.get_dummies(dataset,drop_first=True).astype(int);

#extracting the input values from dataset.
independent = dataset[["age","bmi","children","sex_male","smoker_yes"]];

#extracting the output values from dataset.
dependent = dataset["charges"];

#output.
x_train,x_test,y_train,y_test = train_test_split(independent,dependent,test_size=0.30,random_state=0);

#importing AdaBoostRegressor Algorithm.
regressor = AdaBoostRegressor(estimator=None,n_estimators=1,random_state=0,learning_rate=1.0,loss='square');

#fit
regressor.fit(x_train,y_train);

#Prediction
y_pred=regressor.predict(x_test);

#r_score
r_score = r2_score(y_test,y_pred);

print(r_score);





