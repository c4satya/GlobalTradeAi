from app.ml.hs_model import HSModel

class HSClassifierService:

    def __init__(self):
        self.model = HSModel()

    def classify(self, product_description: str):
        return self.model.predict(product_description)
