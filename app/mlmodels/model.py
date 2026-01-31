from catboost import CatBoostRegressor

class MLModel:
    def __init__(self, model_name: str):
        self.model_name = model_name
        self.model = self.load_model(model_name)
    
    def load_model(self, model_name: str):
        model = None
        if model_name == "car_price_predictor":
            model = CatBoostRegressor()
            model.load_model("app/mlmodels/car_price_model.cbm")

        return model
    
    def predict(self, features: dict):
        print("Features received for prediction:", type(features), features)
        features_dict = features.dict()
        features_list = [features_dict[key] for key in features_dict.keys()]
        
        return self.model.predict([features_list])