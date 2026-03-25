import pickle
import os

PROJECT_PATH = os.path.abspath(os.path.dirname(__name__))

def get_soil_map():
    return {0: 'Alluvial Soil', 1: 'Black soil', 2: 'Chalky Soil (Alkaline Soil)', 3: 'Clay', 4: 'Clay Loam Soil', 5: 'Loamy', 6: 'Loamy Soil', 7: 'Marly', 8: 'Marly Soil', 9: 'Peaty Soil', 10: 'Saline Soil', 11: 'Sandy Loam Soil', 12: 'Silty', 13: 'Silty Soil', 14: 'alluvial soil', 15: 'clay soil.', 16: 'loamy soil'}

def predict_soil_model(N,P,K,temperature,ph,rainfall):

    soiltypes = get_soil_map()

    model = pickle.load(open(PROJECT_PATH+"/models/randomforest_model_soil.pickle", 'rb'))

    testrec = [float(N), float(P), float(K), float(temperature), float(ph),float(rainfall)]
    print(testrec)

    result = model.predict([testrec])
    print(result)

    return soiltypes[result[0]]