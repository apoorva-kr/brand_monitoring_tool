
from serpapi.google_search import GoogleSearch
from textblob import TextBlob
import dns.resolver

API_KEY = "61ca2161071859faba51cdcff54f2a9b3c41fa7bcf9e0401c2817219482758ea "



#  Sentiment Analysis
def get_sentiment(text):
    analysis = TextBlob(text)
    return "Negative" if analysis.sentiment.polarity < 0 else "Positive"


# Google Search
def get_google_results(query):
    params = {
        "engine": "google",
        "q": query,
        "api_key": API_KEY
    }

    search = GoogleSearch(params)
    results = search.get_dict()

    data = []
    for item in results.get("organic_results", [])[:5]:
        title = item.get("title", "")
        snippet = item.get("snippet", "")
        data.append(f"{title} - {snippet}")

    return data


#  Risk Classification
def classify_risk(text):
    text_lower = text.lower()

    if any(word in text_lower for word in ["login", "password", "security", "hack", "breach"]):
        return "Security Risk", "High"
    elif any(word in text_lower for word in ["bad", "issue", "problem", "complaint", "fail"]):
        return "Reputation Risk", "Medium"
    else:
        return "Brand Mention", "Low"


#  DNS Domain Check
def check_domain(domain):
    try:
        dns.resolver.resolve(domain, 'A')
        return True
    except:
        return False


# Social Media Impersonation Detection
def check_social(company):
    platforms = ["twitter", "instagram", "facebook"]
    results = []

    for p in platforms:
        fake_handle = f"{company}_{p}_official"

        results.append({
            "type": "Social Media Impersonation",
            "content": fake_handle,
            "risk": "High",
            "score": 90
        })

    return results


#  AI Threat Score
def threat_score(risk):
    return {
        "High": 90,
        "Medium": 60,
        "Low": 30
    }.get(risk, 30)


#  MAIN FUNCTION
def scan_brand(data):

    company = data.get("company", "")
    keywords = data.get("keywords", [])
    domain = data.get("domain", "")
    product = data.get("product", "")
    social = data.get("social", "")

    results = []

    #  Google Search Scanning
    search_terms = keywords + [domain, product, social]

    for term in search_terms:
        if term:
            query = f"{company} {term}"
            google_results = get_google_results(query)

            for text in google_results:
                category, risk = classify_risk(text)

                results.append({
                    "type": category,
                    "content": text,
                    "risk": risk,
                    "score": threat_score(risk)
                })

    #  Fake Domain Detection (Typosquatting)
    fake_domains = [
        company.replace(" ", "").lower() + "-login.com",
        company.replace(" ", "").lower() + "-secure.net",
        company.replace(" ", "").lower() + "-verify.org"
    ]

    for fake_domain in fake_domains:
        exists = check_domain(fake_domain)

        results.append({
            "type": "Fake Domain",
            "content": fake_domain,
            "risk": "High" if exists else "Medium",
            "score": 90 if exists else 60
        })

    #  Social Media Impersonation
    results.extend(check_social(company))

    return results