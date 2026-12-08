import numpy as np
import pandas as pd
import src.config as c, src.data as d
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OrdinalEncoder
from sklearn.model_selection import train_test_split



def clean_data(df):
    df=df.copy()
    bad_data=(df["Year_of_Construction"] >2026) & (df["TypeofRating"]!= "Provisional")
    df=df[~bad_data]
    bad_targets=(df["BerRating"]<c.BER_MIN) | (df["BerRating"]>c.BER_MAX)
    df=df[~bad_targets]
    df=df.dropna(subset=["BerRating"])
    return df 

def split_data(df,Y):
    X=df.drop(columns=["BerRating",'EnergyRating','TypeofRating'])
    X_train,X_test,Y_train,Y_test=train_test_split(X,Y,test_size=0.3,train_size=0.7,random_state=c.SPLIT_SEED)
    X_train=X_train.copy()
    X_test=X_test.copy()

    for col in ["MainSpaceHeatingFuel", "MainWaterHeatingFuel"]:
        X_train[col]=X_train[col].fillna("Unknown")
        X_test[col]=X_test[col].fillna("Unknown")
    
    return X_train,X_test,Y_train,Y_test

def fill_numeric(train, others):
    train = train.copy()
    others = [o.copy() for o in others]

    for i in [train] + others:
        i["NoStoreys"] = i["NoStoreys"].replace(0, np.nan)
        i["SHRenewableResources"]=i["SHRenewableResources"].replace(0, np.nan)
        
    for col in c.NUM_FILL:
        med = train[col].median()
        for i in [train] + others:
            i[col] = i[col].fillna(med)
    
    return train, others

#split the train data into validation and train_fit sets
def val_train_split(X_train,Y_train,X_test):
    X_train_fit,X_val,Y_train_fit,Y_val=train_test_split(X_train, Y_train, test_size=0.2, train_size=0.8, random_state=c.SPLIT_SEED)
    
    train,others=fill_numeric(X_train_fit, [X_val, X_test])
    X_train_fit= train
    X_val=others[0]
    X_test=others[1]
    
    return X_train_fit,X_val,Y_train_fit,Y_val,X_test


#Odinal encoding for categorical columns
def preprocess_xgb(X_train_fit,X_test,X_val):
    cat_col_trans=ColumnTransformer(
        transformers=[
            ("ord",OrdinalEncoder(handle_unknown="use_encoded_value",unknown_value=np.nan),[
             "CountyName","WallGroup",
             "DwellingTypeDescr", "MainSpaceHeatingFuel", 
             "MainWaterHeatingFuel","UndergroundHeating"
             ]),
        ],
        remainder="passthrough",
    )
    X_train_fitted=cat_col_trans.fit_transform(X_train_fit)
    X_val_fitted=cat_col_trans.transform(X_val)
    X_test_fitted=cat_col_trans.transform(X_test)
    
    return X_train_fitted, X_val_fitted, X_test_fitted, cat_col_trans
    
def add_features(df):
    df=df.copy()
    df=uv_window(df)
    df=uv_roof(df)
    df=uv_wall(df)
    df=wall_group(df)
    
    return df

def uv_window(df):
    df=df.copy()
    df["UVWindow"]=pd.cut(df["UValueWindow"], 
                    bins=c.WINDOW_EDGES, 
                    labels=c.WINDOW_VALUES, 
                    include_lowest=True).astype(float)
    df.drop(columns=["UValueWindow"], inplace=True)
    return df

def uv_roof(df):
    df=df.copy()
    
    df["UVRoof"]=pd.cut(df["UValueRoof"],
                    bins=c.ROOF_EDGES,
                    labels=c.ROOF_VALUES,
                    include_lowest=True).astype(float)
    df.drop(columns=["UValueRoof"], inplace=True)
    return df

def uv_wall(df):
    df=df.copy()
    df["UValueWall"]=df["UValueWall"].replace(0,np.nan)
    df["UVWall"]=pd.cut(df["UValueWall"],
                    bins=c.WALL_EDGES,
                    labels=c.WALL_VALUES,
                    include_lowest=True).astype(float)
    df.drop(columns=["UValueWall"], inplace=True)
    return df

def wall_group(df):
    df = df.copy()
    df["WallGroup"] = df["FirstWallType_Description"].map(c.WALL_GROUP_MAP).fillna("Unknown")
    df.drop(columns=["FirstWallType_Description"], inplace=True)
    return df




