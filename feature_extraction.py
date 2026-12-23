import re
from urllib.parse import urlparse

def extract_features(url):

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.netloc.lower()
    path = url + parsed.path

    digits = sum(c.isdigit() for c in url)
    letters = sum(c.isalpha() for c in url)
    special = sum(not c.isalnum() for c in url)

    domain_parts = domain.split(".")
    tld = domain_parts[-1] if len(domain_parts) > 1 else ""

    is_ip = bool(re.fullmatch(r"\d{1,3}(?:\.\d{1,3}){3}", domain.split(":")[0]))

    obfuscated = sum(url.lower().count(x) for x in ["%2e", "%2f", "%40", "%3a", "%3d"])

    features = {
        "URLLength": len(url),
        "DomainLength": len(domain),
        "IsDomainIP": int(is_ip),
        "TLDLength": len(tld),
        "NoOfSubDomain": max(0, len(domain_parts) - 2),
        "HasObfuscation": int(obfuscated > 0),
        "NoOfObfuscatedChar": obfuscated,
        "ObfuscationRatio": obfuscated / max(1, len(url)),
        "NoOfLettersInURL": letters,
        "LetterRatioInURL": letters / max(1, len(url)),
        "NoOfDegitsInURL": digits,
        "DegitRatioInURL": digits / max(1, len(url)),
        "NoOfEqualsInURL": url.count("="),
        "NoOfQMarkInURL": url.count("?"),
        "NoOfAmpersandInURL": url.count("&"),
        "NoOfOtherSpecialCharsInURL": special,
        "SpacialCharRatioInURL": special / max(1, len(url)),
        "IsHTTPS": int(parsed.scheme == "https")
    }

    return features