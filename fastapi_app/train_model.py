import joblib
from sklearn.linear_model import LinearRegression
import numpy as np

# Données d'entraînement simples (X: Entrée, y: Sortie attendue)
# On apprend au modèle que y = 2 * x

X = np.array([[1],[2],[3],[4],[5]])
y= np.array([2,4,6,8,10])

#Création et entrainement du modele

model = LinearRegression()
model.fit(X,y)

#Sauvegarde du cristal de savoir
joblib.dump(model, "model.pkl")
print("Modele entrainé et suavegardé sous 'model.pkl' !")