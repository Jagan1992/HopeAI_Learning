import pickle;

filename = "Week3-Machine-Learning-Regression/Random Forest/finalised_model_Random_Forest.sav";

load_model = pickle.load(open(filename,"rb"));

result = load_model.predict([[153441.51,101145.55,407934.54,1,0]]);

print(result);

