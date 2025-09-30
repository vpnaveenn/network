from flask import render_template, request, redirect, url_for
from pytrends.request import TrendReq
from . import trends

@trends.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            keyword = request.form['keyword']
            pytrends = TrendReq(hl='en-US', tz=360)
            pytrends.build_payload([keyword], cat=0, timeframe='today 5-y', geo='', gprop='')
            data = pytrends.interest_over_time()

            if data.empty:
                return render_template('error.html', message=f"No data found for the keyword: {keyword}")

            # Prepare data for Chart.js
            chart_data = {
                'labels': data.index.strftime('%Y-%m-%d').tolist(),
                'values': data[keyword].tolist()
            }
            return render_template('trends.html', chart_data=chart_data, keyword=keyword)
        except Exception as e:
            return render_template('error.html', message=f"An error occurred: {str(e)}")

    return redirect(url_for('main.index'))