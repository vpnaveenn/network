from flask import Blueprint

keyword_analysis = Blueprint('keyword_analysis', __name__)

from . import routes