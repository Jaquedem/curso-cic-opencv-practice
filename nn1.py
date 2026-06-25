## Red neuronal para consumir

import numpy as np
import keras

X = np.array([
    [0 , 0],
    [0 , 1],
    [1 , 0],
    [1 , 1]
])

y=np.array([
    0,
    1,
    1,
    0
])

# Modelo
model = keras.Sequential([
    keras.Input(shape=(2,)),
    keras.layers.Dense(8,activation="relu"),
    keras.layers.Dense(8,activation="relu"),
    keras.layers.Dense(1,activation="sigmoid"),
    ])

# Optimizador para encontrar las bethas
model.compile(
    optimizer = "adam",
    loss = "binary_crossentropy"
)

model.summary()

model.fit(X, y, epochs = 1000, batch_size=2)
# Funcion de perdida cómo es el cambio entre "y" y medir el cambio entre la predicción y la real
# metricas - mse, bce, etc...
model.save("nn1_xor.keras")