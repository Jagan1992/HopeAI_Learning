import pickle;

filename= "Week3-Machine-Learning-Regression/Assignment/finalised_model_Insurance_Charges_SVM.sav";

#load model for testing.
load_model  = pickle.load(open(filename,'rb'));

result = load_model.predict([[32,43,2,0,1]])

print("result={}".format(result));
