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

hide1={"UVWall":5,"WallGroup":"Unknown",
      "UVRoof":5,"UVWindow":5,"NoOfFansAndVents":None}

hide2={"UVWall":5,"WallGroup":"Unknown"}
hide3={"UVRoof":5,}
hide4={"UVWindow":5}
hide5={"NoOfFansAndVents":None}
hide6={"UVWall":5,"WallGroup":"Unknown",
      "UVRoof":5,"UVWindow":5,"NoOfFansAndVents":None,
      "SHRenewableResources":"","HeatSystemControlCat":"",
      "MainSpaceHeatingFuel":"Unknown","MainWaterHeatingFuel":"Unknown",
      "NoOfChimneys":None}

def mask_rows(data,hide):
    data=data.copy()
    for name , value  in hide.items():
        data[name]=value
    return data

def score(data,label):
    rows, kept, rejected = [], [], {}
    for i, record in enumerate(data.to_dict("records")):
        try:
            row, defaulted = prepare(record)
            rows.append(row)
            kept.append(i)
        except ValueError as err:
            reason = str(err).split(":")[0]
            rejected[reason] = rejected.get(reason, 0) + 1

    pred = predict_rows(rows)
    real = Y_test.loc[data.index[kept]].to_numpy()
    band_gap = abs(band_pred(real) - band_pred(pred))

    print(f"\n{label}: kept {len(rows)} of {len(data)} | rejected: {rejected}")
    print("R2:", r2_score(real, pred))
    print("MAE:", mean_absolute_error(real, pred))
    print("exact band:", (band_gap == 0).mean())
    print("within 1 band:", (band_gap <= 1).mean())
    print("within 2 band:",(band_gap <= 2).mean())
    print("within 3 band:",(band_gap<=3).mean())
    

if __name__ == "__main__":
    sample=X_test.sample(20000,random_state=c.SEED)
    good=[]
    for i, record in enumerate(sample.to_dict("records")):
        try:
            row, defaulted = prepare(record)
            good.append(i)
        except ValueError as err:
            pass
    sample=sample.iloc[good]
    score(sample, "all values known")
    score(mask_rows(sample,hide1), "some values masked")
    score(mask_rows(sample, hide2), "mask uvwall and wall group")
    score(mask_rows(sample, hide3), "mask uvroof")
    score(mask_rows(sample, hide4), "mask uvwindow")
    score(mask_rows(sample, hide5), "mask no of fans")
    score(mask_rows(sample, hide6), "mask many values")