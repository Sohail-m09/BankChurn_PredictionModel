from config import Config
from src.data_ingestion import data_ingestion
from src.data_preprocessing import data_preprocessing
from sklearn.model_selection import train_test_split

def model_build(data):
    
    X = data.drop(Config.target, axis=1)
    y = data[Config.target]

    X_train, X_test, y_train, y_test = train_test_split(X, y, 
                                                        test_size=Config.test_size, 
                                                        random_state=Config.random_state)
    # Placeholder for model building steps
    # You can add your model training code here, such as splitting the data, training a model, etc.
    return X_train, X_test, y_train, y_test