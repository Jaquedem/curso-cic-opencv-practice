# API - APPLICATION PROGRAMMING INTERFACE
import numpy as np
from fastapi import FastAPI
import keras

#model =keras.models.load_model("nn1_xor.keras")

app = FastAPI()
@app.get("/.xor")
def xor_predict(x1=0,x2=0):
    x1, x2 = float(x1), float(x2)
    model =keras.models.load_model("nn1_xor.keras")

    #entrada= np.array([[x1, x2]])
    y_pred = model.predict(np.array([[x1,x2]]))[0][0]  
    #y_pred = model.predict (entrada)
    #y_res = float(y_pred)
    #y_print = float(y_pred[0][0])    
    return{
        "x1":x1,
        "x2":x2,
        "yp":float(y_pred)    
    }


