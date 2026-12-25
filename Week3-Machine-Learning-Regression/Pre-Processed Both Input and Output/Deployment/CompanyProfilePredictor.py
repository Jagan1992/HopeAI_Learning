import pandas as pd;
import pickle;
from sklearn.model_selection import train_test_split;
from sklearn.preprocessing import StandardScaler;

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
#PreProcessing the input values of x for prediction.
standardscaler_x_input = StandardScaler();
x_train = standardscaler_x_input.fit_transform(x_train);
x_test = standardscaler_x_input.transform(x_test);

#PreProcessing the input values of y for prediction.
standardscaler_y_input = StandardScaler();
y_train = standardscaler_y_input.fit_transform(y_train);
x_test = standardscaler_y_input.transform(y_test);

filename = "Week3-Machine-Learning-Regression/Pre-Processed Both Input and Output/finalised_model_SVM-PreInput-Output.sav";

#Convert the input values of x to preInput values for prediction.
preInput = standardscaler_x_input.transform([[1300,12000,4000,0,1]]);

#load model for testing.
load_model = pickle.load(open(filename,"rb"));

result = load_model.predict(preInput);

#Convert the input values of y to preInput values for prediction.
preOutput = standardscaler_y_input.inverse_transform([result]);

print(preOutput);









