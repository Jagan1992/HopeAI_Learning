import pandas as pd;
from sklearn.model_selection import train_test_split;
from sklearn.linear_model import LinearRegression;
from sklearn.metrics import r2_score;
from sklearn.svm import SVR;
from sklearn.preprocessing import StandardScaler;
from sklearn.tree import DecisionTreeRegressor;
import matplotlib.pyplot as plot;
from sklearn import tree;
from sklearn.ensemble import RandomForestRegressor;
import pickle;

dataset = pd.read_csv("Week3-Machine-Learning-Regression/Assignment/insurance_pre.csv");

#it contains some categorical data we need to use nominal data for one hot encoding for multiple column expansion.
#dataset = pd.get_dummies(dataset).astype(int);
dataset = pd.get_dummies(dataset, drop_first=True).astype(int);

#extracting the input values from dataset.
independent = dataset[["age","bmi","children","sex_male","smoker_yes"]];

#extracting the output values from dataset.
depedendent = dataset["charges"];

#Output.
x_train,x_test,y_train,y_test = train_test_split(independent,depedendent,test_size=0.30,random_state=0);

#importing MultipleLinear Regression Algorithm
regressor = LinearRegression(fit_intercept=True,copy_X=True,n_jobs=None,positive=False);
#Multiple Linear Regression R2_Score - 0.78913454847886

#Standardisation for SVM algorithm.
#standscaler = StandardScaler();
#x_train = standscaler.fit_transform(x_train);
#x_test = standscaler.transform(x_test);

#importing Support Vector Machine Algorithm
#regressor = SVR(kernel='poly',degree=5,gamma="scale",coef0=0.5,shrinking=True,cache_size=200,verbose=False,max_iter=-1,C=2000);
#Support Vector Machine Algorithm R2_Score = 0.8696947323237165

#importing Decision Tree Algorithm
#regressor = DecisionTreeRegressor(criterion="absolute_error",splitter="best",max_depth=None,min_samples_split=2,min_samples_leaf=1,
                                 #min_weight_fraction_leaf=0.0,max_features=None,random_state=0,max_leaf_nodes=20,min_impurity_decrease=0.0,
                                #ccp_alpha=0.0,monotonic_cst=None);

#Decision Tree Algorithm R2_Score = 0.8858482559667264

#importing Random Forest Algorithm.
#regressor = RandomForestRegressor(n_estimators=50,criterion='squared_error', max_depth=None, min_samples_split=50, min_samples_leaf=1, 
                                  #min_weight_fraction_leaf=0.0, max_features=1.0, max_leaf_nodes=None, min_impurity_decrease=0.0,
                                 #bootstrap=True, oob_score=False, n_jobs=None, random_state=0, verbose=0, warm_start=False, 
                                 #ccp_alpha=0.0, max_samples=None, monotonic_cst=None);

#Decision Tree Algorithm R2_Score = 0.8822217378292896

#fit
regressor.fit(x_train,y_train);

#import plot for Decision Tree
#tree.plot_tree(regressor);
#plot.show();


#weight
#weight = regressor.coef_;

#bias
#bias = regressor.intercept_;

#Prediction.
y_pred = regressor.predict(x_test);

#r_score.
r_score = r2_score(y_test,y_pred);

print(r_score);

#Save Model File Path for Random Forest
#filename = "Week3-Machine-Learning-Regression/Assignment/finalised_model_Insurance_Charges_Random_Forest.sav";

#save model as Random Forest file
#pickle.dump(regressor,open(filename,"wb"));

#Save Model File Path for Decision Tree
#filename = "Week3-Machine-Learning-Regression/Assignment/finalised_model_Insurance_Charges_Decision_Tree.sav";

#save model as Decision Tree file
#pickle.dump(regressor,open(filename,"wb"));

#Save Model File Path for SVM
#filename = "Week3-Machine-Learning-Regression/Assignment/finalised_model_Insurance_Charges_SVM.sav";

#save model as SVM file
#pickle.dump(regressor,open(filename,"wb"));

#Save Model File Path for Multiple Linear File
filename = "Week3-Machine-Learning-Regression/Assignment/finalised_model_Insurance_Charges_Decision_Tree.sav";

#save model as Multiple Linear file
pickle.dump(regressor,open(filename,"wb"));













