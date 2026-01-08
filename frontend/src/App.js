import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [url, setUrl] = useState('');
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const checkURL = async () => {
    if (!url.trim()) {
      setError('Please enter a URL to analyze');
      return;
    }

    setError('');
    setResult(null);
    setLoading(true);

    try {
      const response = await axios.post('http://localhost:5000/check-url', {
        url: url
      });
      setResult(response.data);
    } catch (err) {
      setError('Analysis failed. Please check the URL and try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !loading) {
      checkURL();
    }
  };

  const getThreatLevel = (score) => {
    if (score >= 80) return 'LOW';
    if (score >= 50) return 'MEDIUM';
    return 'HIGH';
  };

  const getStatusIcon = (color) => {
    if (color === 'green') return '✓';
    if (color === 'orange') return '⚠';
    return '✕';
  };

  const handleNewScan = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setUrl('');
    setResult(null);
    setError('');
  };

  const handleClearInput = (e) => {
    e.preventDefault();
    e.stopPropagation();
    setUrl('');
  };

  const handleInputChange = (e) => {
    setUrl(e.target.value);
  };

  return (
    <div className="App">
      {/* Animated Background */}
      <div className="cyber-grid"></div>
      
      {/* Header */}
      <header className="header">
        <div className="logo">
          <span className="logo-icon">⚡</span>
          <span className="logo-text">URL<span className="highlight">Guard</span></span>
        </div>
        <div className="tagline">Advanced Threat Intelligence Platform</div>
      </header>

      {/* Main Content */}
      <main className="main-content">
        <div className="scan-section">
          <h1 className="main-title">
            <span className="gradient-text">URL Security Scanner</span>
          </h1>
          <p className="subtitle">
            Real-time malicious URL detection powered by AI & threat intelligence
          </p>

          {/* Input Section */}
          <div className="input-wrapper">
            <div className="input-group">
              <div className="input-icon">🔍</div>
              <input
                type="text"
                className="url-input-pro"
                placeholder="Enter URL to scan (e.g., https://example.com)"
                value={url}
                onChange={handleInputChange}
                onKeyPress={handleKeyPress}
                disabled={loading}
              />
              {url && !loading && (
                <button 
                  className="clear-button"
                  onClick={handleClearInput}
                  type="button"
                >
                  ✕
                </button>
              )}
              <button 
                className={`scan-button ${loading ? 'scanning' : ''}`}
                onClick={checkURL}
                disabled={loading || !url.trim()}
                type="button"
              >
                {loading ? (
                  <>
                    <span className="spinner"></span>
                    SCANNING
                  </>
                ) : (
                  <>
                    <span className="button-icon">⚡</span>
                    ANALYZE
                  </>
                )}
              </button>
            </div>
          </div>

          {/* Error Message */}
          {error && (
            <div className="alert alert-error">
              <span className="alert-icon">⚠</span>
              {error}
            </div>
          )}

          {/* Results */}
          {result && (
            <div className={`results-panel ${result.color}`}>
              {/* Header */}
              <div className="results-header">
                <div className="status-badge">
                  <span className="status-icon">{getStatusIcon(result.color)}</span>
                  <span className="status-text">{result.status}</span>
                </div>
                <div className="threat-level">
                  <span className="threat-label">THREAT LEVEL:</span>
                  <span className={`threat-value ${result.color}`}>
                    {getThreatLevel(result.score)}
                  </span>
                </div>
              </div>

              {/* Score Visualization */}
              <div className="score-section">
                <div className="score-circle">
                  <svg viewBox="0 0 200 200" className="progress-ring">
                    <circle
                      className="progress-ring-bg"
                      cx="100"
                      cy="100"
                      r="85"
                    />
                    <circle
                      className="progress-ring-progress"
                      cx="100"
                      cy="100"
                      r="85"
                      style={{
                        strokeDashoffset: 534 - (534 * result.score) / 100
                      }}
                    />
                  </svg>
                  <div className="score-content">
                    <div className="score-number">{result.score}</div>
                    <div className="score-label">SECURITY SCORE</div>
                  </div>
                </div>
              </div>

              {/* Findings */}
              <div className="findings-section">
                <h3 className="section-title">
                  <span className="title-icon">📊</span>
                  SECURITY ANALYSIS
                </h3>
                <div className="findings-grid">
                  {result.issues.map((issue, index) => (
                    <div key={index} className="finding-item">
                      <span className="finding-bullet">▸</span>
                      <span className="finding-text">{issue}</span>
                    </div>
                  ))}
                </div>
              </div>

              {/* URL Info */}
              <div className="url-info">
                <div className="info-label">ANALYZED URL:</div>
                <div className="info-value">{result.url}</div>
              </div>

              {/* Footer */}
              <div className="results-footer">
                <div className="footer-item">
                  <span className="footer-icon">🕐</span>
                  <span>Scanned: {new Date().toLocaleString()}</span>
                </div>
                <div className="footer-item">
                  <span className="footer-icon">🛡️</span>
                  <span>7 Security Checks</span>
                </div>
              </div>

              {/* Scan New Button */}
              <div className="scan-new-section">
                <button 
                  className="scan-new-button" 
                  onClick={handleNewScan}
                  type="button"
                >
                  <span className="button-icon">⚡</span>
                  SCAN NEW URL
                </button>
              </div>
            </div>
          )}
        </div>

        {/* Features Grid */}
        {!result && !loading && (
          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">🔐</div>
              <h3>HTTPS Validation</h3>
              <p>Verify SSL/TLS encryption</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🎯</div>
              <h3>Phishing Detection</h3>
              <p>Identify suspicious patterns</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🌐</div>
              <h3>Domain Analysis</h3>
              <p>Check domain reputation</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🤖</div>
              <h3>AI-Powered</h3>
              <p>Machine learning detection</p>
            </div>
          </div>
        )}
      </main>

      {/* Footer */}
      <footer className="footer">
        <p>Powered by Advanced Threat Intelligence • URLGuard v1.0</p>
      </footer>
    </div>
  );
}

export default App;
