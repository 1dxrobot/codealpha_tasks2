from urllib.parse import urlparse

BAD_DOMAINS = [
    "secure-login-update.com",
    "verify-account-now.com",
    "paypal-security-check.com"
]

def check_domain_reputation(url):
    domain = urlparse(url).netloc

    if domain in BAD_DOMAINS:
        return "Malicious (Known Phishing Domain)"
    elif "google.com" in domain or "microsoft.com" in domain:
        return "Trusted"
    else:
        return "Unknown - Further analysis required"
