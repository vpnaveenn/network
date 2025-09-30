from flask import Flask

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'dev' # In a real app, this should be a secure, secret value.

    from .main import main as main_blueprint
    app.register_blueprint(main_blueprint)

    from .trends import trends as trends_blueprint
    app.register_blueprint(trends_blueprint, url_prefix='/trends')

    from .keyword_analysis import keyword_analysis as keyword_analysis_blueprint
    app.register_blueprint(keyword_analysis_blueprint, url_prefix='/keyword-analysis')

    from .competitor_analysis import competitor_analysis as competitor_analysis_blueprint
    app.register_blueprint(competitor_analysis_blueprint, url_prefix='/competitor-analysis')

    from .niche_assistant import niche_assistant as niche_assistant_blueprint
    app.register_blueprint(niche_assistant_blueprint, url_prefix='/niche-assistant')

    return app