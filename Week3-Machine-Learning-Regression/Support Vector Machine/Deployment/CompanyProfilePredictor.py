import pickle;

filename = "Week3-Machine-Learning-Regression/Support Vector Machine/finalised_model_Support_Vector_Machine.sav";

load_model = pickle.load(open(filename,"rb"));

result = load_model.predict([[1300,1400,1500,1,0]]);

print(result);