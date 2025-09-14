# from flask import Flask, request, render_template
# import pickle
# import numpy as np
# import re
# from datetime import datetime

# app = Flask(__name__)

# # Load model
# with open("model.pkl", "rb") as f:
#     model = pickle.load(f)

# history = []

# @app.route("/")
# def home():
#     return render_template("index1.html")

# @app.route("/predict", methods=["POST"])
# def predict():
#     try:
#         data = request.form["features"]
#         print("Raw User Input:", data)

#         # Clean input: remove brackets, quotes
#         cleaned_data = (
#             data.replace("(", "")
#             .replace(")", "")
#             .replace("[", "")
#             .replace("]", "")
#             .replace("'", "")
#             .replace('"', "")
#             .strip()
#         )

#         # Split by comma OR space using regex
#         numbers = re.split(r'[,\s]+', cleaned_data)

#         # Convert safely to float
#         features = [float(x) for x in numbers if x.strip() != ""]
#         # for x in numbers:
#         #     if x.strip() != "":
#         #         try:
#         #             features.append(float(x))
#         #         except ValueError:
#         #             print(f"Skipping invalid value: {x}")

#         if len(features) != 31:
#             return render_template("index1.html", message=[f"Error: Expected 31 features, but got {len(features)}"], history=history   )

#         # Reshape for prediction
#         final_features = np.array(features).reshape(1, -1)

#         # Model prediction
#         prediction = model.predict(final_features)[0]

#         # Message for template
#         if prediction == 1:
#             message = ["cancerous"]
#             note = "please consult a doctor for further evaluation."
#             image = "img.jpg"
#         else:
#             message = ["not cancerous", "No cancer detected. You appear safe based on input features."]
#             image = "images safe .jpeg"
#             note = "healthy person"

#         print("Prediction:", message[0])
#         return render_template("index1.html", message=message, note=note, image=image)

#     except Exception as e:
#         return render_template("index1.html", message=[f"Error: {str(e)}"])




# if __name__ == "__main__":
#     app.run(debug=True)

from flask import Flask, request, render_template
import pickle
import numpy as np
import re
from datetime import datetime

app = Flask(__name__)

# Load model
with open("model.pkl", "rb") as f:
    model = pickle.load(f)

# Store prediction history
history = []

@app.route("/")
def home():
    return render_template("index1.html", history=history)

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.form["features"]

        # Clean input
        cleaned_data = (
            data.replace("(", "")
            .replace(")", "")
            .replace("[", "")
            .replace("]", "")
            .replace("'", "")
            .replace('"', "")
            .strip()
        )

        # Split by commas or spaces
        numbers = re.split(r'[,\s]+', cleaned_data)

        # Convert safely to float
        features = []
        for x in numbers:
            if x.strip() != "":
                try:
                    features.append(float(x))
                except ValueError:
                    print(f"Skipping invalid value: {x}")

        if len(features) != 31:  # check correct number of features
            return render_template("index1.html",
                                 message={"result": "error",
                         "note": f"Expected 31 features but got {len(features)}",
                         "image": ""},
                           history=history)

        final_features = np.array(features).reshape(1, -1)

        # Prediction
        prediction = model.predict(final_features)[0]

        if prediction == 1:
            message = ["cancerous"]
            note = "Please consult a doctor immediately."
            image = "img.jpg"
        else:
            message = ["not cancerous", "No cancer detected. You appear safe based on input features."]
            note = "No cancer detected."
            image = "images safe .jpeg"

        # Save to history
        history.append({
            "features": data,
            "result": message[0],
            "note": note,
            "image": image,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })

        return render_template("index1.html", message=message, history=history)

    except Exception as e:
        return render_template("index1.html",message={"result": "error","note": f"Error: {str(e)}","image": ""}, 
                            history=history)
    

if __name__ == "__main__":
    app.run(debug=True)
