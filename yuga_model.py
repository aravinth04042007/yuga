import numpy as np
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.metrics import mean_absolute_error


class YugaPurityModel:

    def __init__(self):
        np.random.seed(0)

        tablets = {
            "Paracetamol": np.random.normal(0.75, 0.02, 100),
            "Dolo 650": np.random.normal(0.78, 0.02, 100),
            "Azithromycin": np.random.normal(0.65, 0.03, 100),
            "Vitamin C": np.random.normal(0.85, 0.01, 100)
        }

        self.ideal_df = pd.DataFrame(tablets)


    def predict(self, user_values, tablet_name):

        ideal_values = self.ideal_df[tablet_name].values.reshape(1, -1)

        if len(user_values) < 100:
            user_values = np.pad(user_values, (0, 100-len(user_values)), 'edge')
        else:
            user_values = user_values[:100]

        user_values = user_values.reshape(1, -1)

        cos_sim = float(cosine_similarity(ideal_values, user_values)[0][0])
        mae = mean_absolute_error(ideal_values.flatten(), user_values.flatten())
        std_diff = abs(np.std(ideal_values) - np.std(user_values))

        cos_score = cos_sim * 100
        mae_score = max(0, 100 - (mae * 200))
        std_score = max(0, 100 - (std_diff * 300))

        purity = round((cos_score*0.4 + mae_score*0.3 + std_score*0.3), 2)

        result = "PURE" if purity >= 90 else "ADULTERATED"

        return purity, result
