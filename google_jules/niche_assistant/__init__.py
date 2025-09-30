from flask import Blueprint

niche_assistant = Blueprint('niche_assistant', __name__)

from . import routes