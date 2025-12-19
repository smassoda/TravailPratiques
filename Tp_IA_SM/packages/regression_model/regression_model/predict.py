import numpy as np
import pandas as pd

from regression_model.processing.data_management import load_pipeline
from regression_model.config import config
from regression_model.processing.validation import validate_inputs
from regression_model import __version__ as _version

import logging


_logger = logging.getLogger(__name__)

pipeline_file_name = f"{config.PIPELINE_SAVE_FILE}{_version}.pkl"
_price_pipe = load_pipeline(file_name=pipeline_file_name)


def make_prediction(input_data: dict) -> dict:
     # 🔹 Cas 1 : appelé depuis l’API Flask
    if isinstance(input_data, dict):
        df = pd.DataFrame(input_data["inputs"])

    # 🔹 Cas 2 : appelé depuis les tests (DataFrame direct)
    elif isinstance(input_data, pd.DataFrame):
        df = input_data.copy()
     # Cas 3 : tests API Flask (liste de dictionnaires)
    elif isinstance(input_data, list):
        df = pd.DataFrame(input_data)    

    else:
        raise TypeError("input_data must be a dict or a pandas DataFrame")

    # ✅ CORRECTION DU NOM DE COLONNE
    if "FirstFlrSF" in df.columns:
        df = df.rename(columns={ "1stFlrSF":"FirstFlrSF"})

    # DEBUG (temporaire)
    print("DF columns =>", df.columns.tolist())

    # 3 Validation métier existante
    validated_data = validate_inputs(df)

    # 4 Prédiction
    predictions = _price_pipe.predict(validated_data[config.FEATURES])
    
    output = np.exp(predictions)

    results = {"predictions": output, "version": _version}

    _logger.info(
        f"Making predictions with model version: {_version} "
        f"Inputs: {validated_data} "
        f"Predictions: {results}"
    )

    return results