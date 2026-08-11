"""
DeepShield AI – Flask Entry Point
"""
import os
from app import create_app

app = create_app()

if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "1") == "1"
    print(f"\n[DeepShield AI] Backend running on http://localhost:{port}\n")
    app.run(host="0.0.0.0", port=port, debug=debug)
