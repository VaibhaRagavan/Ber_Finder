import pandas as pd
import numpy as np 


cols=[
    "CountyName", "DwellingTypeDescr", "Year_of_Construction", "TypeofRating",
    "EnergyRating", "BerRating", "GroundFloorArea(sq m)", "NoStoreys",
    "NoOfChimneys","NoOfFansAndVents",
    "UndergroundHeating","MainSpaceHeatingFuel", "MainWaterHeatingFuel",
    "UValueWindow","UValueRoof","UValueWall","FirstWallType_Description",
    "HeatSystemControlCat","SHRenewableResources",
    
    ]

#Band_Limits=[25, 50, 75, 100, 125, 150, 175, 200, 225, 260, 300, 340, 380, 450]
#Band_Names=["A1","A2","A3","B1","B2","B3","C1","C2","C3","D1","D2","E1","E2","F","G"]
Band_Limits=[42,75,150,225,275,325,375]
Band_Names=["A0","A","B","C","D","E","F","G"]
def load_data(path):
    df = pd.read_csv(path ,sep="\t",encoding="latin-1",
    dtype=str,
    usecols=cols,
    on_bad_lines="skip",   
    quoting=3,             
    low_memory=False)
    col_typeconv=["BerRating", "GroundFloorArea(sq m)", 
                  "NoStoreys", "Year_of_Construction",
                  "NoOfChimneys","NoOfFansAndVents",
                    "UValueWindow","UValueRoof",
                    "UValueWall","HeatSystemControlCat",
                    "SHRenewableResources"
                  ]
    
    for col in col_typeconv:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    for i in cols:
        if i not in col_typeconv:
            df[i]=df[i].str.strip()
    return df

##finding the band for a given value based on the limit 
def band_pred(values):
    return np.digitize(values,Band_Limits,right=True)

