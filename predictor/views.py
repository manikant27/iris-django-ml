from django.shortcuts import render
from .ml_model import model

def home(request):
    prediction = None
    species = ["Setosa", "Versicolor", "Virginica"]

    if request.method == "POST":
        sl = float(request.POST['sepal_length'])
        sw = float(request.POST['sepal_width'])
        pl = float(request.POST['petal_length'])
        pw = float(request.POST['petal_width'])

        result = model.predict([[sl, sw, pl, pw]])
        prediction = species[result[0]]

    return render(request, "predictor/home.html", {
        "prediction": prediction
    })
