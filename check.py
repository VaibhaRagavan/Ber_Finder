import joblib
import pandas as pd
import numpy as np
from  src.inference import pipe,prepare,predict_rows
from sklearn.metrics import r2_score , mean_absolute_error
import src.data as d ,src.config as c ,src.preprocessing as p
from src.data import band_pred

data=d.load_data(c.DATA_PATH)
cleaned_data=p.clean_data(data)
df=p.add_features(cleaned_data)
X_train,X_test,Y_train,Y_test=p.split_data(df,df["BerRating"])

needed = ["CountyName", "DwellingTypeDescr", "Year_of_Construction", "GroundFloorArea(sq m)",
          "UndergroundHeating", "HeatSystemControlCat", "SHRenewableResources",
          "UVWindow", "UVRoof", "UVWall"]
sample=X_test.dropna(subset=needed).sample(20000,random_state=c.SEED)

##prepareing each row 
rows,keep,rejected=[],[],{}
sample_dict= sample.to_dict("records")

for i in range(len(sample_dict)):
    try:
        row,defaulted=prepare(sample_dict[i])
        rows.append(row)
        keep.append(i)
    except ValueError as err:
        reason= str(err).split(":")[0]
        rejected[reason]=rejected.get(reason,0)+1
print("kept", len(rows), "of", len(sample), "| rejected:", rejected)

##Predict with function and direct predict 
my_pred=predict_rows(rows)
direct_pred=pipe.predict(sample.iloc[keep]) 
print("r2 score of my pred vs direct pred", r2_score(my_pred, direct_pred))
print("Biggest difference:", np.abs(my_pred-direct_pred).max())

##Predict BER
real=Y_test.loc[sample.index[keep]].to_numpy()
real_band=band_pred(real)
pred_band=band_pred(my_pred)
print("R2:", r2_score(real, my_pred))
print("MAE:", mean_absolute_error(real, my_pred))
print("exact band:", (real_band == pred_band).mean())
print("within 1 band:", (abs(real_band - pred_band) <= 1).mean())




