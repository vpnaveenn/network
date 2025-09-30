from flask import Blueprint

competitor_analysis = Blueprint('competitor_analysis', __name__)

from . import routes