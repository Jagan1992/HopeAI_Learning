import pickle;

#Decision Tree.
filename= "Week3-Machine-Learning-Regression/Assignment/finalised_model_Insurance_Charges_Decision_Tree.sav";

#load model for testing.
load_model  = pickle.load(open(filename,'rb'));

result = load_model.predict([[60,38.84,2,1,1]])

print(result);
