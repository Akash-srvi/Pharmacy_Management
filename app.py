from flask import Flask, render_template, request, jsonify
import MySQLdb

app = Flask(__name__)

# MySQL configuration (adjust for XAMPP)
db = MySQLdb.connect(
    host="localhost",
    user="root",
    passwd="",  # Leave blank for XAMPP unless password is set
    db="pharmacy_db"  # Database name
)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/execute_query", methods=["POST"])
def execute_query():
    query = request.form.get("query")
    cursor = db.cursor()
    try:
        cursor.execute(query)
        if query.strip().lower().startswith("select"):
            results = cursor.fetchall()
            columns = [desc[0] for desc in cursor.description]
            return jsonify({"success": True, "columns": columns, "results": results})
        else:
            db.commit()
            return jsonify({"success": True, "message": "Query executed successfully."})
    except Exception as e:
        return jsonify({"success": False, "error": str(e)})
    finally:
        cursor.close()

if __name__ == "__main__":
    app.run(debug=True)
