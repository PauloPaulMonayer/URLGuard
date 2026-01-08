import re
from urllib.parse import urlparse
import requests
from config import GOOGLE_SAFE_BROWSING_API_KEY


class URLChecker:
    """
    Advanced URL Security Checker
    Performs comprehensive security analysis on URLs
    """
    
    def __init__(self, url):
        """
        Initialize the URL checker with target URL
        """
        self.url = url
        self.parsed_url = urlparse(url)
        self.issues = []
        self.score = 100  # Perfect score = 100
    
    def check_protocol(self):
        """
        Check 1: HTTPS Protocol Validation
        Verifies if the URL uses secure HTTPS protocol
        """
        if self.parsed_url.scheme != 'https':
            self.issues.append("⚠ Missing HTTPS encryption")
            self.score -= 30
            return False
        return True
    
    def check_suspicious_keywords(self):
        """
        Check 2: Suspicious Keyword Detection
        Identifies common phishing-related keywords
        """
        suspicious_words = ['login', 'verify', 'account', 'secure', 'update', 'confirm', 
                          'banking', 'paypal', 'signin', 'credential']
        
        found_keywords = []
        for word in suspicious_words:
            if word in self.url.lower():
                found_keywords.append(word)
                self.score -= 15
        
        if found_keywords:
            self.issues.append(f"⚠ Suspicious keywords detected: {', '.join(found_keywords)}")
            return False
        
        return True
    
    def check_url_length(self):
        """
        Check 3: URL Length Analysis
        Phishing URLs are often excessively long
        """
        if len(self.url) > 100:
            self.issues.append(f"⚠ Suspicious URL length ({len(self.url)} characters)")
            self.score -= 20
            return False
        return True
    
    def check_ip_address(self):
        """
        Check 4: IP Address Detection
        Legitimate sites use domain names, not raw IP addresses
        """
        ip_pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        
        if re.search(ip_pattern, self.parsed_url.netloc):
            self.issues.append("⚠ Using IP address instead of domain name")
            self.score -= 40
            return False
        return True
    
    def check_suspicious_tld(self):
        """
        Check 5: Top-Level Domain (TLD) Analysis
        Checks for suspicious domain extensions
        """
        suspicious_tlds = ['.tk', '.ml', '.ga', '.cf', '.gq', '.xyz', '.top', '.work', 
                          '.click', '.link', '.pw', '.cc']
        
        domain = self.parsed_url.netloc.lower()
        for tld in suspicious_tlds:
            if domain.endswith(tld):
                self.issues.append(f"⚠ Suspicious TLD detected: {tld}")
                self.score -= 25
                return False
        return True
    
    def check_subdomain_depth(self):
        """
        Check 6: Subdomain Analysis
        Excessive subdomains are often used in phishing attacks
        """
        domain = self.parsed_url.netloc
        subdomain_count = domain.count('.') - 1
        
        if subdomain_count > 3:
            self.issues.append(f"⚠ Excessive subdomains detected ({subdomain_count})")
            self.score -= 20
            return False
        return True
    
    def check_google_safe_browsing(self):
        """
        Check 7: Google Safe Browsing API
        Queries Google's threat intelligence database
        """
        if not GOOGLE_SAFE_BROWSING_API_KEY or GOOGLE_SAFE_BROWSING_API_KEY == "YOUR_API_KEY_HERE":
            return True
        
        api_url = f"https://safebrowsing.googleapis.com/v4/threatMatches:find?key={GOOGLE_SAFE_BROWSING_API_KEY}"
        
        payload = {
            "client": {
                "clientId": "urlguard-scanner",
                "clientVersion": "1.0.0"
            },
            "threatInfo": {
                "threatTypes": ["MALWARE", "SOCIAL_ENGINEERING", "UNWANTED_SOFTWARE", 
                              "POTENTIALLY_HARMFUL_APPLICATION"],
                "platformTypes": ["ANY_PLATFORM"],
                "threatEntryTypes": ["URL"],
                "threatEntries": [{"url": self.url}]
            }
        }
        
        try:
            response = requests.post(api_url, json=payload, timeout=5)
            result = response.json()
            
            if "matches" in result:
                threat_type = result["matches"][0]["threatType"]
                self.issues.append(f"🚨 CRITICAL: Google detected threat - {threat_type}")
                self.score = 0  # Critical threat = 0 score
                return False
            
            return True
            
        except Exception as e:
            print(f"Google Safe Browsing API Error: {e}")
            return True
    
    def run_all_checks(self):
        """
        Execute all security checks and return results
        """
        # Run all security checks
        self.check_protocol()
        self.check_suspicious_keywords()
        self.check_url_length()
        self.check_ip_address()
        self.check_suspicious_tld()
        self.check_subdomain_depth()
        self.check_google_safe_browsing()
        
        # Determine status based on score
        if self.score >= 80:
            status = "✓ SECURE"
            color = "green"
        elif self.score >= 50:
            status = "⚠ SUSPICIOUS"
            color = "orange"
        else:
            status = "✕ DANGEROUS"
            color = "red"
        
        return {
            "url": self.url,
            "status": status,
            "score": max(0, self.score),  # Ensure score doesn't go negative
            "color": color,
            "issues": self.issues if self.issues else ["✓ All security checks passed"]
        }
