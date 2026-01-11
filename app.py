from flask import Flask, render_template
import mysql.connector

app = Flask(__name__)

# Database connection helper
def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ek@1258_1258",   # replace with your MySQL Workbench password
        database="ipl_project"
    )
    return conn

# Home route: shows all years
@app.route('/')
def home():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Select Year column (capital Y) from Years table
    cursor.execute("SELECT Year FROM Years ORDER BY Year ASC")
    years = cursor.fetchall()

    cursor.close()
    conn.close()

    # Pass years to template
    return render_template('index.html', years=years)

# Season route: shows teams + summary for a given year
@app.route('/season/<int:year>')
def season(year):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Get year info from Years table
    cursor.execute("SELECT * FROM Years WHERE Year = %s", (year,))
    year_info = cursor.fetchone()

    # Get teams for that year
    cursor.execute("SELECT * FROM Teams WHERE year_id = %s", (year_info['year_id'],))
    teams = cursor.fetchall()

    # Get season summary for that year
    cursor.execute("SELECT * FROM SeasonSummary WHERE Year = %s", (year,))
    summary = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template('season.html', year=year_info, teams=teams, summary=summary)

if __name__ == '__main__':
    app.run(debug=True)