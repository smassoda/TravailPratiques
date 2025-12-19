from marshmallow import Schema, fields
from marshmallow import ValidationError
import pandas as pd
import typing as t
import json


class InvalidInputError(Exception):
    """Invalid model input."""




class HouseDataRequestSchema(Schema):
    # Numerical
    MSSubClass = fields.Integer(required=True)
    OverallQual = fields.Integer(required=True)
    OverallCond = fields.Integer(required=True)
    YearRemodAdd = fields.Integer(required=True)
    BsmtFullBath = fields.Integer(required=True)
    Fireplaces = fields.Integer(required=True)
    GarageCars = fields.Integer(required=True)
    YrSold = fields.Integer(required=True)

    LotFrontage = fields.Float(allow_none=True)
    GrLivArea = fields.Float(required=True)
    #FirstFlrSF = fields.Int(required=True, data_key="1stFlrSF")
    {"1stFlrSF": fields.Float(required=True)}

    # Categorical
    MSZoning = fields.String(required=True)
    Neighborhood = fields.String(required=True)
    RoofStyle = fields.String(required=True)
    MasVnrType = fields.String(allow_none=True)
    BsmtQual = fields.String(allow_none=True)
    BsmtExposure = fields.String(allow_none=True)
    HeatingQC = fields.String(required=True)
    CentralAir = fields.String(required=True)
    KitchenQual = fields.String(required=True)
    FireplaceQu = fields.String(allow_none=True)
    GarageType = fields.String(allow_none=True)
    GarageFinish = fields.String(allow_none=True)
    PavedDrive = fields.String(required=True)

class MultipleHousePriceInputSchema(Schema):
    inputs = fields.List(fields.Nested(HouseDataRequestSchema))

def _filter_error_rows(errors: dict,
                       validated_input: t.List[dict]
                       ) -> t.List[dict]:
    """Remove input data rows with errors."""

    indexes = errors.keys()
    # delete them in reverse order so that you
    # don't throw off the subsequent indexes.
    for index in sorted(indexes, reverse=True):
        del validated_input[index]

    return validated_input



def validate_inputs(*, input_data):
    """
    Validate input JSON using Marshmallow schema.
    Returns:        validated_data (DataFrame)
        errors (list)
    """

    schema = HouseDataRequestSchema(strict=False)
    errors = []
    validated_rows = []

    for idx, row in enumerate(input_data):
        data, err = schema.load(row)
        if err:
            errors.append({"index": idx, "errors": err})
        else:
            validated_rows.append(data)

    validated_df = pd.DataFrame(validated_rows)

    return validated_df, errors
