from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>Evaluation Plan</title>
    </head>
    <body style="font-family:Arial;text-align:center;margin-top:80px;">
        <h1>Student Evaluation Plan</h1>

        <table border="1" align="center" cellpadding="10">
            <tr>
                <th>Stage</th>
                <th>Status</th>
            </tr>

            <tr>
                <td>Build</td>
                <td>Completed</td>
            </tr>

            <tr>
                <td>Test</td>
                <td>Passed</td>
            </tr>

            <tr>
                <td>Release</td>
                <td>Ready</td>
            </tr>

            <tr>
                <td>Deploy</td>
                <td>Running</td>
            </tr>
        </table>

    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)