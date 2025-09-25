from flask import Flask, render_template, request
from pytrends.request import TrendReq

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        try:
            keyword = request.form['keyword']
            pytrends = TrendReq(hl='en-US', tz=360)
            pytrends.build_payload([keyword], cat=0, timeframe='today 5-y', geo='', gprop='')
            data = pytrends.interest_over_time()

            if data.empty:
                return render_template('error.html', message=f"No data found for the keyword: {keyword}")

            data = data.to_html()
            return render_template('trends.html', data=data)
        except Exception as e:
            return render_template('error.html', message=f"An error occurred: {str(e)}")

    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)