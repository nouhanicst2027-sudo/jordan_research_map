import requests

api_key = open("key.txt").read().strip()

url = "https://api.openalex.org/works"
filters = "authorships.institutions.country_code:JO,language:ar|en,publication_year:>2015"

for field in ["publication_year", "primary_topic.field.id"]:
    params = {"filter": filters, "group_by": field, "api_key": api_key}
    response = requests.get(url, params=params, timeout=30)

    if response.status_code != 200:
        print("المشكلة:", response.status_code)
        print(response.text.replace(api_key, "***"))
        break

    data = response.json()
    print("\n-----", field, "-----")
    print("العدد الكلي:", data["meta"]["count"])
    for group in data["group_by"]:
        print(group["key_display_name"], group["count"])