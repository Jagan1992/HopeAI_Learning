import pandas as pd;
import sklearn.model_selection as model_selection;
from sklearn.ensemble import RandomForestRegressor;
from sklearn.model_selection import GridSearchCV;
from sklearn.preprocessing import StandardScaler, scale;
from sklearn.metrics import r2_score;

dataset = pd.read_csv("Week3-Machine-Learning-Regression/Cross Validation/GridSearch/insurance_pre.csv");

#it contains some categorical data we need to use nominal data for one hot encoding for multiple column expansion.
#dataset = pd.get_dummies(dataset).astype(int);
dataset = pd.get_dummies(dataset,drop_first=True).astype(int);

#extracting the input values from dataset.
independent = dataset[["age","bmi","children","sex_male","smoker_yes"]];

#extracting the output values from dataset.
dependent = dataset["charges"];

#Split into training set and test.
x_train,x_test,y_train,y_test =  model_selection.train_test_split(independent,dependent,test_size=1/3,random_state=0);

#Standardisation
#sc = StandardScaler();
#x_train = sc.fit_transform(x_train);
#x_test = sc.transform(x_test);

#GridSearch with RF..
param_grid = {'criterion':['friedman_mse', 'squared_error', 'poisson', 'absolute_error'],'max_features':['sqrt','log2'],'n_estimators':[100,200],'max_depth':[10,20],'min_samples_split':[2],'min_samples_leaf':[1],'random_state':[0]};

grid = GridSearchCV(RandomForestRegressor(),param_grid,refit=True,verbose=3,n_jobs=-1);

#fitting the model for grid search
grid.fit(x_train,y_train);

#print best param after tuning
re = grid.cv_results_;

#print(results of grid search)
grid_predictions = grid.predict(x_test);

#print r2Score report
r_score = r2_score(y_test,grid_predictions);

print("The R_score value for best parameter {}:".format(grid.best_params_),r_score);

table = pd.DataFrame.from_dict(re);

print(table)

#input params dynamic.
age_input = float(input("Age:"));

bmi_input = float(input("BMI:"));

children_input = float(input("Children:"));

sex_input = int(input("Sex 0 or 1:"));

smoker_input = int(input("Smoker 0 or 1:"));

future_input = [[age_input,bmi_input,children_input,sex_input,smoker_input]];

#Predict insurance charges using the best tuned Random Forests model.
future_prediction = grid.predict(future_input);

print("The future prediction for Insurance Charges is: {}".format(future_prediction));




