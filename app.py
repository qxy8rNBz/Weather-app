from flask import Flask, render_template, request
import requests

app = Flask(__name__)

Api_key = "f48a9dbf2f8a1bf8c8b71b0cb7f30bb1"


@app.route("/", methods=["GET","POST"])

def index():
    weather = None
    error = None
    forecast =[]
    

    if request.method == "POST":
        city = request.form["city"]
        
        url = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={Api_key}&units=metric"
        response = requests.get(url)
        data = response.json()
        
        
        if data["cod"] == "200":
    
            
            
            for item in data["list"][:5]:
                forecast.append({
                    "time" : item["dt_txt"],
                    "temp" : item["main"]["temp"],
                    "desc" : item["weather"][0]["description"] 
                })
        else:
            error = 'City Not Found...'
            
    return render_template("index.html", forecast=forecast, error=error)


if __name__ == "__main__":
    app.run()
       