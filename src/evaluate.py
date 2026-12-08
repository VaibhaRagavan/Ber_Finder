from src.data import band_pred
from sklearn import metrics
import numpy as np
from sklearn.pipeline import Pipeline
import src.preprocessing as p
import time
import pandas as pd
from pathlib import Path
import joblib,os
from xgboost import XGBClassifier
import src.config as c

MAE_LOW,MAE_HIGH=0,1000

##Evaluate metrics of the Regression model
def evaluate_reg(name,Y_true,Y_pred,train_time):
    Y_true=np.asarray(Y_true)
    Y_pred=np.asarray(Y_pred)   

    mask=(Y_true>=MAE_LOW)&(Y_true<=MAE_HIGH)
    true_band, pred_band=band_pred(Y_true), band_pred(Y_pred)
    return {
        "Name": name,
        "R2_Score": metrics.r2_score(Y_true, Y_pred),
        "MAE": metrics.mean_absolute_error(Y_true, Y_pred),
        "MedAE": metrics.median_absolute_error(Y_true, Y_pred),
        "Train_Time": train_time,
        f"MAE({MAE_LOW}-{MAE_HIGH})":metrics.mean_absolute_error(Y_true[mask],Y_pred[mask]),
        "Exact band":np.mean(true_band==pred_band),
        "within 1 band":np.mean(np.abs(true_band-pred_band)<=1),
    }

##Processing the .
def processing(evaluator,name,model,X_train_fit,Y_train_fit,X_val,Y_val,X_test,Y_test,clip=None,overwrite=False):
    model_path = Path(c.MODEL_DIR) / f"{name}.pkl"
    if model_path.exists() and not overwrite:
        raise FileExistsError(f"{model_path.name} already exists. Use a new name or overwrite=True.")
    model_path.parent.mkdir(parents=True, exist_ok=True)
    
    if clip is None:
        Y_train_enc,Y_val_enc,Y_test_enc=Y_train_fit,Y_val,Y_test
    else:
        Y_train_enc=np.clip(Y_train_fit, 0, clip)
        Y_val_enc=np.clip(Y_val, 0, clip)
        Y_test_enc=Y_test

    X_train_fitted,X_val_fitted,X_test_fitted,preprocessor=p.preprocess_xgb(X_train_fit, X_test, X_val)
    t1=time.time()
    model.fit(X_train_fitted, Y_train_enc ,eval_set=[(X_val_fitted, Y_val_enc)],verbose=50)
    train_time=time.time()-t1
    Y_pred=model.predict(X_test_fitted)
    res=evaluator(name,Y_test_enc,Y_pred,train_time)
    res["Best iteration"] = model.best_iteration
    res["Best score"]=model.best_score
    res["max_depth"] = model.max_depth
    res["learning_rate"] = model.learning_rate

    pipe=Pipeline([("preprocessor", preprocessor), ("model", model)])

    joblib.dump(pipe, model_path)
    res["Model size(mb)"]=os.path.getsize(model_path)/(1024*1024)
    return res

