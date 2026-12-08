import joblib
import pandas as pd
import numpy as np 
from src.data import Band_Limits,Band_Names
from src.data import band_pred
from sklearn.compose import ColumnTransformer 
from sklearn.preprocessing import OrdinalEncoder
pipe = joblib.load("./XGBR_model.pkl")
entry=["dublin","house",2025,140,3,2,1,"naturalvent","yes","electric","electric"]
data=pd.DataFrame([entry],columns=["CountyName", "DwellingTypeDescr", "Year_of_Construction", "GroundFloorArea(sq m)", "NoStoreys", "NoOfChimneys","NoOfFansAndVents","VentilationMethod","UndergroundHeating","MainSpaceHeatingFuel","MainWaterHeatingFuel"])

result=pipe.predict(data)
print(result)
band=band_pred(result)[0]
print(Band_Names[band])

