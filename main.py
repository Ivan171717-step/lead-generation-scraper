from bs4 import BeautifulSoup
import pandas as pd
import re
import os

def extract_email(text):
    match = re.search(r"[\w\.-]+@[\w\.-]+", text)
    return match.group(0) if match else ""

def extract_phone(text):
    match = re.search(r"\+?\d[\d\s()-]{7,}\d", text)
    return match.group(0) if match else ""

def scrape_leads():
    with open("sample_companies.html", "r", encoding="utf-8") as file:
        soup = BeautifulSoup(file, "html.parser")

    companies = soup.select(".company")
    data = []

    for c in companies:
        text = c.get_text(" ", strip=True)
        name = c.find("h2").text
        email = extract_email(text)
        phone = extract_phone(text)
        website = c.find("a")["href"]

        data.append({
            "name": name,
            "email": email,
            "phone": phone,
            "website": website
        })

    return data

def save(data):
    os.makedirs("output", exist_ok=True)
    df = pd.DataFrame(data)
    df = df.drop_duplicates(subset=["email"])
    df.to_csv("output/leads.csv", index=False)
    print("Saved to output/leads.csv")

if __name__ == "__main__":
    leads = scrape_leads()
    save(leads)
