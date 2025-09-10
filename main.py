import os
import uuid
from flask import Flask, request, render_template, send_from_directory

app = Flask(__name__)

# Base upload folder
app.config['UPLOAD_FOLDER'] = "user_uploads"
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)  # ensure main folder exists


@app.route("/")
def index():
    return render_template("index.html")  # you should have templates/index.html


@app.route("/create", methods=["GET", "POST"])
def create():
    if request.method == "POST":
        # Generate unique folder for each upload
        rec_id = str(uuid.uuid1())
        folder_path = os.path.join(app.config['UPLOAD_FOLDER'], rec_id)
        os.makedirs(folder_path, exist_ok=True)

        # Save description text
        desc_path = os.path.join(folder_path, "desc.txt")
        with open(desc_path, "w", encoding="utf-8") as f:
            f.write("Auto-generated description")  # you can change this

        # Handle file upload
        if "file1" in request.files:
            file = request.files["file1"]
            if file.filename != "":
                file_path = os.path.join(folder_path, file.filename)
                file.save(file_path)
                print("File saved to:", file_path)
            else:
                print("No file uploaded!")

        return f"Upload successful! Folder ID: {rec_id}"

    # If GET request → show upload form
    return render_template("create.html")  # you should have templates/create.html


# Serve uploaded files (optional)
@app.route("/uploads/<rec_id>/<filename>")
def uploaded_file(rec_id, filename):
    return send_from_directory(os.path.join(app.config['UPLOAD_FOLDER'], rec_id), filename)


if __name__ == "__main__":
    app.run(debug=True)
