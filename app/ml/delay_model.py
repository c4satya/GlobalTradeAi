import xgboost as xgb
import pickle

class DelayModel:

    def __init__(self):
        self.model = pickle.load(open("models/delay_model.pkl", "rb"))

    def predict(self, features):
        return self.model.predict([features])[0]
