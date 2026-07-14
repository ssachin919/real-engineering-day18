from flask import Flask, jsonify

app = Flask(__name__)


@app.get("/")
def home():
    return jsonify({
        "message": "Welcome to the Flask Course API"
    })


@app.get("/health")
def health_check():
    return jsonify({
        "status": "healthy",
        "framework": "Flask"
    })


@app.get("/courses")
def get_courses():
    courses = [
        {
            "id": 1,
            "title": "Python for Beginners",
            "duration": "4 weeks"
        },
        {
            "id": 2,
            "title": "React Fundamentals",
            "duration": "6 weeks"
        },
        {
            "id": 3,
            "title": "Backend Development",
            "duration": "8 weeks"
        }
    ]

    return jsonify({
        "count": len(courses),
        "courses": courses
    })


if __name__ == "__main__":
    app.run(debug=True)