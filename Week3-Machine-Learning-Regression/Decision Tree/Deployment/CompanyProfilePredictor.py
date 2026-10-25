import pickle;

filename = "Week3-Machine-Learning-Regression/Decision Tree/finalised_model_Decision_Tree.sav";

load_model = pickle.load(open(filename,'rb'));

result = load_model.predict([[150000,50000,500000,1,0]]);

print(result);
