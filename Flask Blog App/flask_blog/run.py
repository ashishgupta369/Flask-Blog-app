import sys, os
sys.path.append(os.path.dirname(__file__))   # ✅ Fix path issue

from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)

