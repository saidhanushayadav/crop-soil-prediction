from django.shortcuts import render

from crop.crop_model import get_soil_map, predict_crop_model
from crop.fertilizer_model import get_fertilizer_soil_map, get_fertilizer_crop_map, predict_fertilizer_model
from crop.soil_model import predict_soil_model
from crop.yield_model import get_yield_state_map, get_yield_district_map, get_yield_season_map, get_yield_crop_map, \
    predict_yield_model


def predict_soil(request):

    return render(request, 'soil.html')

def predict_soil_action(request):
    N = request.GET['N']
    P = request.GET['P']
    K = request.GET['K']
    temperature = request.GET['temperature']
    ph = request.GET['ph']
    rainfall = request.GET['rainfall']

    result = predict_soil_model(N, P, K, temperature, ph, rainfall)

    output = "Predicted Soil:" + str(result)

    return render(request, 'soil.html', {"output": output})

#-----------------------------------------------------------------------------------------------

def predict_crop(request):
    soils = get_soil_map()
    return render(request, 'crop.html',{"soils": soils})

def predict_crop_action(request):
    N = request.GET['N']
    P = request.GET['P']
    K = request.GET['K']
    temperature = request.GET['temperature']
    ph = request.GET['ph']
    rainfall = request.GET['rainfall']
    soiltype = request.GET['soiltype']

    result = predict_crop_model(N, P, K, temperature, ph, rainfall, soiltype)

    output = "Predicted Crop:" + str(result)

    return render(request, 'crop.html', {"output": output, "soils": get_soil_map()})

#-----------------------------------------------------------------------------------------------

def predict_yield(request):
    return render(request, 'yield.html',{"states":get_yield_state_map(),"districts":get_yield_district_map(),"seasons":get_yield_season_map(),"crops":get_yield_crop_map()})

def predict_yield_action(request):

    State_Name = request.GET['State_Name']
    District_Name = request.GET['District_Name']
    Season = request.GET['Season']
    Crop = request.GET['Crop']
    Area = request.GET['Area']

    result = predict_yield_model(State_Name, District_Name, Season, Crop, Area)

    output = "Predicted Yield:" + str(result)

    return render(request, 'yield.html',
                  {"output": output, "states": get_yield_state_map(), "districts": get_yield_district_map(),
                   "seasons": get_yield_season_map(), "crops": get_yield_crop_map()})

#-----------------------------------------------------------------------------------------------

def predict_fertilizer(request):
    return render(request, 'fertilizer.html',{"soils":get_fertilizer_soil_map(),"crops":get_fertilizer_crop_map()})

def predict_fertilizer_action(request):

    Temperature = request.GET['temperature']
    Humidity = request.GET['humidity']
    Moisture = request.GET['moisture']
    Soil = request.GET['soil']
    Crop = request.GET['crop']
    Nitrogen = request.GET['N']
    Potassium = request.GET['P']
    Phosphorous = request.GET['K']

    result = predict_fertilizer_model(Temperature, Humidity, Moisture, Soil, Crop, Nitrogen, Potassium, Phosphorous)

    output = "Predicted Fertilizer:" + str(result)

    return render(request, 'fertilizer.html',
                  {"output": output, "soils": get_fertilizer_soil_map(), "crops": get_fertilizer_crop_map()})

#-----------------------------------------------------------------------------------------------