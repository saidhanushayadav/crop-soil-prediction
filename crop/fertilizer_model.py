import pickle
import os

PROJECT_PATH = os.path.abspath(os.path.dirname(__name__))

def get_fertilizer_crop_map():
    return {0: 'Barley', 1: 'Cotton', 2: 'Ground Nuts', 3: 'Maize', 4: 'Millets', 5: 'Oil seeds', 6: 'Paddy', 7: 'Pulses',
     8: 'Sugarcane', 9: 'Tobacco', 10: 'Wheat'}

def get_fertilizer_soil_map():
    return {0: 'Black', 1: 'Clayey', 2: 'Loamy', 3: 'Red', 4: 'Sandy'}

def get_fertilizer_fertilizer_map():
    return {0: '10-26-26', 1: '14-35-14', 2: '17-17-17', 3: '20-20', 4: '28-28', 5: 'DAP', 6: 'Urea'}

def predict_fertilizer_model(temperature,humidity,moisture,soil,crop,N,P,K):

    fertilizernames = get_fertilizer_fertilizer_map()

    model = pickle.load(open(PROJECT_PATH + "/models/xgb_pipeline_fertilizer.pkl", 'rb'))

    testrec = [float(temperature), float(humidity), float(moisture), float(soil), float(crop), float(N),
               float(P), float(K)]

    print(testrec)

    result = model.predict([testrec])

    print(result)

    return fertilizernames[result[0]]