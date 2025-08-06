from flask import Flask, render_template, request, jsonify
import gspread
from oauth2client.service_account import ServiceAccountCredentials

app = Flask(__name__)

# Google Sheets API Setup
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("credentials.json", scope)
client = gspread.authorize(creds)
sheet = client.open("Client Self-Assessment").sheet1  # Change if your sheet name differs

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/submit", methods=["POST"])
def submit():
    data = request.json
    username = data['username']
    week = data['week']
    ratings = data['ratings']
    remarks = data['remarks']

    # Append data to sheet (Order: Name, Week, Ratings..., Remarks)
    row = [username, week] + ratings + [remarks]
    sheet.append_row(row)

    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=True)
