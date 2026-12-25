import pandas as pd;
import pickle;
from sklearn.model_selection import train_test_split;
from sklearn.preprocessing import StandardScaler;
from sklearn.svm import SVR;
from sklearn.metrics import r2_score;



dataset = pd.read_csv("Week3-Machine-Learning-Regression/Pre-Processed Both Input and Output/50_Startups.csv");


#it contains some categorical data we need to use nominal data for one hot encoding for multiple column expansion.
#dataset = pd.get_dummies(dataset).astype(int);
dataset = pd.get_dummies(dataset,drop_first=True).astype(int);

#extracting the input values from dataset.
independent = dataset[["R&D Spend","Administration","Marketing Spend","State_Florida","State_New York"]];

#extracting the output values from dataset.
dependent = dataset[["Profit"]];

#Output.
x_train,x_test,y_train,y_test = train_test_split(independent,dependent,test_size=0.30,random_state=0);

#Standardization.
#PreProcessing the input values of x for prediction.
StandardScaler_x_input = StandardScaler();
x_train = StandardScaler_x_input.fit_transform(x_train);
x_test = StandardScaler_x_input.transform(x_test);

#PreProcessing the output values of y for prediction.
StandardScaler_y_output = StandardScaler();
y_train = StandardScaler_y_output.fit_transform(y_train);
y_test = StandardScaler_y_output.transform(y_test);

#import SVM algorithm.
regressor = SVR(kernel="rbf",C=1000);

regressor.fit(x_train,y_train);

#Prediction.
y_pred = regressor.predict(x_test);

#r_score.
r_score = r2_score(y_test,y_pred);

print(r_score);

#Save Model File Path.
filename = "week3-Machine-Learning-Regression/Pre-Processed Both Input and Output/finalised_model_SVM-PreInput-Output.sav";

#Save model as file.
pickle.dump(regressor,open(filename,"wb"));

#Convert the input values to preInput values for prediction.
preInput = StandardScaler_x_input.transform([[1300,12000,4000,0,1]]);

#load model for testing.
load_model = pickle.load(open(filename,"rb"));

result = load_model.predict(preInput);

print(result);

#Convert the input values to preInput values for prediction.
preOutput = StandardScaler_y_output.inverse_transform([result]);

print(preOutput);








