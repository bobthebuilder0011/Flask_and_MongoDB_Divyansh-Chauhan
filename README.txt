Flask & MongoDB Assignment - Divyansh Chauhan
================================================

GitHub Repository: https://github.com/bobthebuilder0011/Flask_and_MongoDB_Divyansh-Chauhan
GitHub Profile:    https://github.com/bobthebuilder0011

Contents:
- app.py                               (Flask application with /api, /, and /success routes)
- data.json                            (Backend JSON data served by /api)
- templates/index.html                 (Frontend submission form with inline error display)
- templates/success.html               (Success redirect page: "Data submitted successfully")
- requirements.txt                     (Python dependencies)
- .env.example                         (MongoDB Atlas environment variable template)
- Flask_and_MongoDB_Documentation.docx (Source code, screenshots, and explanations)
- screenshots/                         (Terminal screenshots for Task 1 and Task 2)

How to Run:
1. Install dependencies:
   pip install -r requirements.txt
2. Copy .env.example to .env and set your MongoDB Atlas MONGO_URI.
3. Start the Flask app:
   python app.py
4. Open:
   - http://127.0.0.1:5000/api  (JSON API Route)
   - http://127.0.0.1:5000/     (Frontend Form)
