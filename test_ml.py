import pytest
import numpy as np
from sklearn.ensemble import RandomForestClassifier

from ml.data import apply_label
from ml.model import train_model, compute_model_metrics, inference


def test_apply_labels():
    """
    Test that binary predictions return the correct salary labels.
    """
    assert apply_label(np.array([0])) == "<=50K"
    assert apply_label(np.array([1])) == ">50K"


def test_train_model():
    """
    Test that the model uses Random Forest and returns predictions.
    """
    X_train = np.array([[1, 2], [2, 3], [4, 5], [5, 6]])
    y_train = np.array([0, 0, 1, 1])

    model = train_model(X_train, y_train)

    assert isinstance(model, RandomForestClassifier)

    predictions = inference(model, X_train)

    assert isinstance(predictions, np.ndarray)
    assert predictions.shape == y_train.shape
    assert set(predictions).issubset({0, 1})


def test_compute_model_metrics():
    """
    Test that precision, recall, and F1 return expected values.
    """
    y = np.array([0, 0, 1, 1])
    preds = np.array([0, 1, 1, 1])

    precision, recall, fbeta = compute_model_metrics(y, preds)

    assert precision == pytest.approx(2 / 3)
    assert recall == pytest.approx(1.0)
    assert fbeta == pytest.approx(0.8)
