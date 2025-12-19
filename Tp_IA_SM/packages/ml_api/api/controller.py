from flask import Blueprint, request, jsonify,render_template
from regression_model.predict import make_prediction
from regression_model import __version__ as _version
from ml_api.api.validation import MultipleHousePriceInputSchema
from ml_api.api.config import get_logger
from ml_api.api.validation import validate_inputs
from ml_api.api import __version__ as api_version

_logger = get_logger(logger_name=__name__)


prediction_app = Blueprint('prediction_app', __name__)


@prediction_app.route('/health', methods=['GET'])
def health():
    if request.method == 'GET':
        _logger.info('health status OK')
        return 'ok'


@prediction_app.route('/version', methods=['GET'])
def version():
    if request.method == 'GET':
        return jsonify({'model_version': _version,
                        'api_version': api_version})


@prediction_app.route("/v1/predict/regression", methods=["POST"])
def predict():
    json_data = request.get_json()
    _logger.debug(f"Received inputs: {json_data}")

    #validated_data, errors = validate_inputs(input_data=json_data)
    # ✅ Supporte les deux formats (tests + UI)
    if isinstance(json_data, dict) and "inputs" in json_data:
        input_data = json_data["inputs"]
    elif isinstance(json_data, list):
        input_data = json_data
    else:
        return jsonify(
        {"errors": [{"_schema": ["Invalid input format"]}]}
        ), 400

    validated_data, errors = validate_inputs(input_data=input_data)
    #if validated_data.empty:
    #    return jsonify(
    #        {"predictions": [], "version": None, "errors": errors}
    #   ), 422

    #predictions = make_prediction(input_data=validated_data)
    predictions = make_prediction(input_data=json_data)
    return jsonify(
        {
            "predictions": predictions["predictions"].tolist(),
            "version": predictions["version"]
            ,"errors": errors,
        }
    ), 200

@prediction_app.route("/", methods=["GET"])
def index():
    return render_template("index.html")
    

