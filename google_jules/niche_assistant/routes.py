from flask import render_template, request
from . import niche_assistant

@niche_assistant.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        interests = request.form['interests']

        # Placeholder for the niche recommendation engine.
        # This will later be powered by data from the keyword and competitor analysis modules.
        results = {
            "interests": interests,
            "recommendations": [
                {
                    "niche": "Vintage Cat Lover Shirts",
                    "demand": "High",
                    "competition": "Medium",
                    "keywords": ["retro cat t-shirt", "funny cat shirt", "vintage feline apparel"]
                },
                {
                    "niche": "Coffee Enthusiast Mugs",
                    "demand": "High",
                    "competition": "High",
                    "keywords": ["coffee lover mug", "programmer coffee cup", "caffeine addict gift"]
                }
            ]
        }

        return render_template('niche_results.html', results=results)

    return render_template('niche_tool.html')