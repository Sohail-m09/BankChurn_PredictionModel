from config import Config
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import pickle

def model_evaluation(X_train, X_test, y_train, y_test):
    
    rf = RandomForestClassifier(random_state=Config.random_state)
    rf.fit(X_train, y_train)
    y_pred = rf.predict(X_test)
    classification_rep = classification_report(y_test, y_pred)
    cf_matrix = confusion_matrix(y_test, y_pred)
    # Placeholder for model evaluation steps
    # You can add your model evaluation code here, such as generating classification report, confusion matrix, etc.
    return classification_rep, cf_matrix