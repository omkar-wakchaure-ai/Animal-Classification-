from flask import Flask, render_template, request
import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET","POST"])
def index():

    prediction=None
    confidence=None
    image_path=None

    if request.method=="POST":

        file=request.files["file"]

        if file:

            filepath=os.path.join(UPLOAD_FOLDER,file.filename)
            file.save(filepath)

            prediction="Cattle"
            confidence=94

            image_path=filepath

    return render_template(
        "index.html",
        prediction=prediction,
        confidence=confidence,
        image_path=image_path
    )

if __name__=="__main__":
    app.run(debug=True)