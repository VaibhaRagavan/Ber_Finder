import src.config as c
import joblib
import pandas as pd
import numpy as np 
from src.data import Band_Names, band_pred
from pathlib import Path
pipe = joblib.load(Path(c.MODEL_DIR) / "XGBR_final_model.pkl")
DONT_KNOW=5
MIN_YEAR=1750
MAX_YEAR=2027
MIN_AREA=15
MAX_AREA=3000
HEAT_CONTROL_DEFAULT = 2      
RENEWABLES_DEFAULT = 1 
CAN_BE_UNKNOWN = ["MainSpaceHeatingFuel", "MainWaterHeatingFuel", "WallGroup"]
COUNTS = ["NoStoreys", "NoOfChimneys", "NoOfFansAndVents"]
NO_ROOF_HOMES = ["Mid-floor apartment", "Ground-floor apartment"]
Features=list(pipe.named_steps["preprocessor"].named_steps["cols"].feature_names_in_)


##Getting the actual names and values
def allowed_value_name():
    pre = pipe.named_steps["preprocessor"]      
    ct = pre.named_steps["cols"]                
    enc = ct.named_transformers_["ord"]         
    return {name: list(cats) for name, cats in zip(enc.feature_names_in_, enc.categories_)}
allowed_values=allowed_value_name()

##Check the allowed values for the input
def check_allowed_names(inputs, allowed_values):
    for name, value in inputs.items():
        if name in allowed_values and value not in allowed_values[name]:
            raise ValueError(f"{value} is not a valid {name}, setting to {allowed_values[name][0]}")
           
##Guess from the year built
def roof_by_year(year):
    if year>=1978:
        return 0.20
    else:
       return 0.40
    
def wall_by_year(year):

    if year>=1978:
        return 0.45
    else:
        return 1.78
    
def window_by_year(year):
    if year>=2011:
        return 1.5
    elif year>=2005: 
        return 2.2
    else:
        return 3.1
    
##check blank 
def is_blank(value):
    if pd.isna(value):
        return True
    return str(value).strip()=="" 

def to_number(name,value):
    if is_blank(value):
        return ValueError(f"{name}: an answer is required")
    try:
        return float(value)
    except(ValueError,TypeError):
        return  ValueError(f"{name}: '{value}' is not a number")

##Check the text
def check_text(input,defaulted):
    for name in allowed_values:
        value=input.get(name)
        if is_blank(value):
            if name in CAN_BE_UNKNOWN:
                input[name]="Unknown"
                defaulted.append(name)
                continue
            raise ValueError(f"{name}: an answer is required")
        found=None
        for option in allowed_values[name]:
            if str(option).lower() == str(value).strip().lower(): 
                found=option
        if found is None:
            raise ValueError(f"{name}: '{value}' is not a valid option")
        input[name]=found 
        if found == "Unknown":
            defaulted.append(name)

##check the numbers
def check_numbers(inputs,defaulted):
    year = to_number("Year_of_Construction", inputs.get("Year_of_Construction"))
    if year < MIN_YEAR or year > MAX_YEAR:
        raise ValueError(f"Year_of_Construction: should be between {MIN_YEAR} and {MAX_YEAR}")
    inputs["Year_of_Construction"] = year   

    area = to_number("GroundFloorArea(sq m)", inputs.get("GroundFloorArea(sq m)"))
    if area < MIN_AREA or area > MAX_AREA:
        raise ValueError(f"GroundFloorArea(sq m): should be between {MIN_AREA} and {MAX_AREA}")
    inputs["GroundFloorArea(sq m)"] = area

    for name in COUNTS:
        value = inputs.get(name)
        if is_blank(value):
            inputs[name] = np.nan
            defaulted.append(name)
        else:
            number=to_number(name, value) 
            if number < 0:
                raise ValueError(f"{name}: should be positive")
            inputs[name] = number

##check the codes
def check_code(inputs, defaulted, name, allowed, default):
    value = inputs.get(name)
    if is_blank(value):
        inputs[name] = default
        defaulted.append(name)
    else:
        number = to_number(name, value)
        if number not in allowed:
            raise ValueError(f"{name}: {number} is not one of {allowed}")
        inputs[name] = number
##check the uvs     
def check_uv(inputs, defaulted, name, allowed, guess):
    value = inputs.get(name)
    if is_blank(value):
        inputs[name] = guess
        defaulted.append(name)
        return
    number = to_number(name, value)
    if number == DONT_KNOW:
        inputs[name] = guess
        defaulted.append(name)
    elif number in allowed:
        inputs[name] = number
    else:
        raise ValueError(f"{name}: {number} is not one of {allowed}")      
    

## prepare the inputs 
def prepare(answers):
    inputs=answers.copy()
    defaulted=[]

    for name in inputs:
        if name not in Features:
            raise ValueError(f"{name} is not a valid feature name")
    check_text(inputs, defaulted)
    check_numbers(inputs, defaulted)
    year=inputs["Year_of_Construction"]
    check_code(inputs, defaulted, "HeatSystemControlCat", [1, 2, 3], HEAT_CONTROL_DEFAULT)
    check_code(inputs, defaulted, "SHRenewableResources", [1, 2, 3, 4, 5, 6], RENEWABLES_DEFAULT)
    check_uv(inputs, defaulted, "UVWall", c.WALL_VALUES, wall_by_year(year))
    check_uv(inputs, defaulted, "UVWindow", c.WINDOW_VALUES, window_by_year(year))
    if inputs["DwellingTypeDescr"] in NO_ROOF_HOMES:
        roof_guess = 0.0
    else:
        roof_guess=roof_by_year(year)
    check_uv(inputs, defaulted, "UVRoof", c.ROOF_VALUES, roof_guess)
    return inputs,defaulted

##predict the result
def predict_rows(rows):
    data=pd.DataFrame(rows)
    data=data[Features]
    return pipe.predict(data)

def predict_ber(answers):
    row,defaulted=prepare(answers)
    value=predict_rows([row])[0]
    band=band_pred([value])[0]
    return {"ber_value": round(float(value), 1),
            "band": Band_Names[band],
            "defaulted": defaulted}

if __name__ == "__main__":
    example = {
        "CountyName": "Dublin 9", "DwellingTypeDescr": "Ground-floor apartment",
        "Year_of_Construction": 2005, "GroundFloorArea(sq m)": 60, "NoStoreys": 1,
        "MainSpaceHeatingFuel": "Electricity", "MainWaterHeatingFuel": "Electricity",
        "SHRenewableResources": 2, "NoOfChimneys": 0, "NoOfFansAndVents": 1,
        "HeatSystemControlCat": 2, "UndergroundHeating": "NO",
        "UVWindow": 5, "UVRoof": 0, "UVWall": 5, "WallGroup": "Filled Cavity",
    }
    print(predict_ber(example))
