from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

HTML_FORM = """
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8">
    <title>File Upload</title>
  </head>
  <body>
    <h1>Upload File</h1>
    <form method=post enctype=multipart/form-data action="/">
      <input type=file name=file>
      <input type=submit value=Upload>
    </form>
  </body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def upload_file():
    if request.method == 'POST':
        file = request.files['file']
        if file:
            file.save(f"./{file.filename}")
            return "File uploaded successfully"
    return HTML_FORM

if __name__ == '__main__':
    app.run(debug=False)
