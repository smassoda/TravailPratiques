import json
import pandas as pd
from regression_model.config import config
from regression_model.processing.data_management import load_dataset



def test_prediction_endpoint_validation_200(flask_test_client):
    # Given
    # Load the test data from the regression_model package.
    # This is important as it makes it harder for the test
    # data versions to get confused by not spreading it
    # across packages.
    test_data = load_dataset(file_name=config.TESTING_DATA_FILE)
    post_json = test_data.to_json(orient='records')

    # When
    response = flask_test_client.post('/v1/predict/regression',
                                      json=json.loads(post_json))

    # Then
    assert response.status_code == 200
    response_json = json.loads(response.data)

    # Check correct number of errors removed
    assert len(response_json.get('predictions')) + len(
        response_json.get('errors')) == len(test_data)



def test_prediction_schema_valid(flask_test_client):
    payload = {
        "inputs": [
            {
                "MSSubClass": 20,
                "OverallQual": 7,
                "OverallCond": 5,
                "YearRemodAdd": 2003,
                "BsmtFullBath": 1,
                "Fireplaces": 0,
                "GarageCars": 2,
                "YrSold": 2008,
                "LotFrontage": 65,
                "GrLivArea": 1710,
                "1stFlrSF": 856,
                "MSZoning": "RL",
                "Neighborhood": "CollgCr",
                "RoofStyle": "Gable",
                "MasVnrType": "BrkFace",
                "BsmtQual": "Gd",
                "BsmtExposure": "No",
                "HeatingQC": "Ex",
                "CentralAir": "Y",
                "KitchenQual": "Gd",
                "FireplaceQu": None,
                "GarageType": "Attchd",
                "GarageFinish": "RFn",
                "PavedDrive": "Y"
            }
        ]
    }

    response = flask_test_client.post(
        "/v1/predict/regression",
        json=payload
    )

    assert response.status_code == 200
    assert "predictions" in response.json
