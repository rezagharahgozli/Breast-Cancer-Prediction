from flask import Flask, render_template, request
import numpy as np
import pandas as pd
import joblib

model=joblib.load('models/model.pkl')
# flask
app = Flask(__name__)




@app.route('/')
def index():
    return render_template("index.html")


@app.route('/predict',methods=['POST'])
def predict():
    featurs=request.form['features']
    featurs_lst=featurs.split(',')
    np_featurs=np.array(featurs_lst,dtype=float)
    pred=model.predict(np_featurs.reshape(1,-1))

    output=["Cancerous" if pred[0]==1 else "Non-cancerous"]

    return render_template('index.html',message=output)


# python main
if __name__ == '__main__':
    app.run(debug=True)