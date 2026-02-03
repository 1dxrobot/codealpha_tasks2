from urllib.parse import urlparse
import re

def extract_features(url):
    parsed = urlparse(url)

    features = {
        "length": len(url),
        "num_dots": url.count("."),
        "num_hyphens": url.count("-"),
        "has_ip": bool(re.search(r"\d+\.\d+\.\d+\.\d+", url)),
        "https": parsed.scheme == "https",
        "suspicious_words": int(bool(re.search(r"login|secure|update|verify", url, re.I))),
        "subdomain_count": len(parsed.netloc.split(".")) - 1
    }

    return features
