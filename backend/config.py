# הגדרות של הפרויקט
import os

# Google Safe Browsing API Key
# קודם ננסה לקרוא מ-environment variable, אם אין - נשתמש במפתח הקבוע
GOOGLE_SAFE_BROWSING_API_KEY = os.environ.get(
    'GOOGLE_API_KEY', 
    'AIzaSyBcjrDtqYvwMScryoDl0iiDpHn2A8kzSDA'
)
