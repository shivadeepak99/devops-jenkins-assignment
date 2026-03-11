from flask import Flask, render_template
import os

app = Flask(__name__)

# Option A: read from student_info.txt (keeps it in repo)
def read_info_file():
    try:
        with open("student_info.txt") as f:
            lines = [l.strip() for l in f if l.strip()]
            # Expecting exactly 3 lines: name, roll, register
            if len(lines) >= 3:
                return {"name": lines[0], "roll": lines[1], "register": lines[2]}
    except Exception:
        pass
    # Option B (fallback): environment vars
    return {
        "name": os.getenv("STUDENT_NAME", "Your Name"),
        "roll": os.getenv("ROLL_NUMBER", "000"),
        "register": os.getenv("REGISTER_NUMBER", "0000")
    }

@app.route("/")
def index():
    info = read_info_file()
    return render_template("index.html", info=info)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)