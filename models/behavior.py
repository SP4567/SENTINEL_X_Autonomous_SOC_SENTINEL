# models/behavior.py
import numpy as np
from sklearn.ensemble import IsolationForest

class BehaviorModel:
    def __init__(self):
        self.model = IsolationForest(contamination=0.01)

    def vectorize(self, event):
        return np.array([
            hash(event["process"]) % 10000,
            hash(event["parent_process"]) % 10000,
            len(event["command_line"]),
        ])

    def train(self, events):
        X = [self.vectorize(e) for e in events]
        self.model.fit(X)

    def score(self, event):
        x = self.vectorize(event).reshape(1, -1)
        return -self.model.decision_function(x)[0]
