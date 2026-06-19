import re
import tldextract

def extract_url_features(url):

    extracted = tldextract.extract(url)

    # Count subdomains
    subdomain_count = (
        len(extracted.subdomain.split("."))
        if extracted.subdomain
        else 0
    )

    # Count digits
    digit_count = sum(c.isdigit() for c in url)

    return [

        # URL Length
        len(url),

        # Number of dots
        url.count("."),

        # Number of hyphens
        url.count("-"),

        # Digit count
        digit_count,

        # HTTPS
        1 if url.startswith("https") else 0,

        # IP directly present in URL
        1 if re.search(r'\d+\.\d+\.\d+\.\d+', url) else 0,

        # Domain Length
        len(extracted.domain),

        # Subdomain Count
        subdomain_count
    ]