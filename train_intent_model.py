# Optional supervised NLP baseline; extend with expert-reviewed farmer queries.
import joblib
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
X=["tomato leaf disease spots","pest attacking cotton","how much water for paddy","when should I irrigate","fertilizer for rice","urea nutrient recommendation","will it rain tomorrow","weather forecast temperature","today mandi price for cotton","market rate maize","which crop can I grow this season","crop suitable for black soil"]
y=["disease","disease","irrigation","irrigation","fertilizer","fertilizer","weather","weather","market","market","crop_selection","crop_selection"]
model=Pipeline([("tfidf",TfidfVectorizer(ngram_range=(1,2))),("clf",LogisticRegression(max_iter=1000))])
model.fit(X,y)
joblib.dump(model,"intent_model.joblib")
print("Saved intent_model.joblib")
