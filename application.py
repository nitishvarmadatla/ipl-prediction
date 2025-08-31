from flask import Flask, render_template, request
import pandas as pd
import joblib

app = Flask(__name__)

# Load model and encoder
forest = joblib.load('forest_model.pkl')
columnTransformer = joblib.load('encoder.pkl')
git

def predict_score(venue, batting_team, bowling_team, runs, wickets, overs,
                  model=forest, encoder=columnTransformer):
    """
    Predict the final IPL score based on inputs
    """
    balls = int(overs) * 6 + round((overs % 1) * 10)
    crr = (runs * 6) / balls if balls else 0

    input_dict = {
        'venue': [venue],
        'batting_team': [batting_team],
        'bowling_team': [bowling_team],
        'runs': [runs],
        'wickets': [wickets],
        'overs': [overs],
        'crr': [crr]
    }
    input_df = pd.DataFrame(input_dict)

    # Transform input
    transformed = encoder.transform(input_df)

    # Predict
    prediction = model.predict(transformed)

    return int(round(prediction[0]))


@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        venue = request.form['venue']
        batting_team = request.form['batting_team']
        bowling_team = request.form['bowling_team']
        runs = int(request.form['runs'])
        wickets = int(request.form['wickets'])
        overs = float(request.form['overs'])

        # Validate overs
        if overs < 5.0:
            return render_template('index.html', error="Overs must be at least 5.0")

        # Predict
        predicted_score = predict_score(venue, batting_team, bowling_team, runs, wickets, overs)

        return render_template('index.html', prediction=predicted_score)

    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)