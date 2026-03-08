import pickle
import string
import os
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer

class ModelManager:
    def __init__(self, base_path="."):
        self.base_path = base_path
        self.ps = PorterStemmer()
        self.stop_words = set(stopwords.words('english'))
        self.punctuation = set(string.punctuation)
        
        # Download NLTK data if not already present
        nltk.download('punkt', quiet=True)
        nltk.download('punkt_tab', quiet=True)
        nltk.download('stopwords', quiet=True)
        
        # Paths for models
        self.config = {
            "spam": {
                "vectorizer": os.path.join(base_path, "spam", "vectorizer.pkl"),
                "model": os.path.join(base_path, "spam", "model.pkl"),
                "labels": {1: "Spam", 0: "Not Spam"},
                "remove_stopwords": True
            },
            "gibberish": {
                "vectorizer": os.path.join(base_path, "gibberish", "vectorizer.pkl"),
                "model": os.path.join(base_path, "gibberish", "model.pkl"),
                "labels": {0: "Gibberish", 1: "Valid"},
                "remove_stopwords": False
            },
            "medical": {
                "vectorizer": os.path.join(base_path, "medical", "vectorizer.pkl"),
                "model": os.path.join(base_path, "medical", "model.pkl"),
                "labels": {1: "Medical", 0: "Not Medical"},
                "remove_stopwords": False
            }
        }
        
        self.models = {}
        self._load_all_models()

    def _load_all_models(self):
        for key, paths in self.config.items():
            if os.path.exists(paths["vectorizer"]) and os.path.exists(paths["model"]):
                with open(paths["vectorizer"], 'rb') as f:
                    v = pickle.load(f)
                with open(paths["model"], 'rb') as f:
                    m = pickle.load(f)
                self.models[key] = {"vectorizer": v, "model": m}
            else:
                print(f"Warning: Model or vectorizer missing for {key}")

    def transform_text(self, text, remove_stopwords=True):
        text = str(text).lower()
        text = nltk.word_tokenize(text)
        
        y = [i for i in text if i.isalnum()]
        
        text = y[:]
        y = [i for i in text if (not remove_stopwords or i not in self.stop_words) and i not in self.punctuation]
        
        return " ".join([self.ps.stem(i) for i in y])

    def predict_all(self, text):
        results = {}
        if not text or text.strip() == "":
            return results

        for key, model_data in self.models.items():
            remove_stopwords = self.config[key]["remove_stopwords"]
            transformed = self.transform_text(text, remove_stopwords=remove_stopwords)
            
            v = model_data["vectorizer"]
            m = model_data["model"]
            
            vector_input = v.transform([transformed])
            # Handle probability if available, otherwise just use predict
            prediction = m.predict(vector_input)[0]
            
            try:
                prob = m.predict_proba(vector_input)[0].tolist()
            except:
                prob = None
                
            results[key] = {
                "label": self.config[key]["labels"].get(prediction, str(prediction)),
                "confidence": max(prob) if prob else 1.0,
                "raw_result": int(prediction)
            }
        return results
