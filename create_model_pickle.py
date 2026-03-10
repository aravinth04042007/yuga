import joblib
from yuga_model import YugaPurityModel

model = YugaPurityModel()

joblib.dump(model, "yuga_model.pkl")

print("yuga_model.pkl created successfully!")
