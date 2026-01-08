from flask import Flask, request, jsonify
from flask_cors import CORS
from url_checker import URLChecker

app = Flask(__name__)
CORS(app)  # Enable CORS for React frontend


@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "service": "URLGuard Security Scanner",
        "version": "1.0.0",
        "endpoints": {
            "health": "/",
            "scan": "/check-url [POST]"
        }
    })


@app.route('/check-url', methods=['POST'])
def check_url():
    """
    URL Security Analysis Endpoint
    Accepts a URL and returns comprehensive security analysis
    """
    # Extract URL from request
    data = request.get_json()
    url = data.get('url', '')
    
    # Validate input
    if not url:
        return jsonify({
            "error": "Missing URL parameter",
            "message": "Please provide a URL to analyze"
        }), 400
    
    # Perform security analysis
    try:
        checker = URLChecker(url)
        result = checker.run_all_checks()
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({
            "error": "Analysis failed",
            "message": str(e)
        }), 500


# Run Flask server
if __name__ == '__main__':
    print("=" * 60)
    print("🛡️  URLGuard Security Scanner")
    print("=" * 60)
    print("Status: Starting server...")
    print("Port: 5000")
    print("Endpoints:")
    print("  - GET  /")
    print("  - POST /check-url")
    print("=" * 60)
    
    app.run(debug=True, port=5000)
