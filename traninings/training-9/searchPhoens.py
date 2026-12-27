import re
import csv
searchedPhones = []

with open("information.txt","r") as infoFile:
    info = infoFile.read()
    pattern = (
        r"Name:(.*?),Family:(.*?),Mobile:(0912\d{7}),"
        r"Postal Code:(.*?),city:(Tehran),Mailing Address:(.*)"
    )

    matches = re.findall(pattern, info)

    for match in matches:
        searchedPhones.append({
            "Name": match[0].strip(),
            "Family": match[1].strip(),
            "Mobile": match[2].strip(),
            "Postal Code": match[3].strip(),
            "city": match[4].strip(),
            "Mailing Address": match[5].strip()
        })

with open("searchedInformation.csv","w",newline="", encoding="utf-8-sig") as searchedFile:
    writer = csv.DictWriter(searchedFile, fieldnames=searchedPhones[0].keys())

    writer.writeheader()
    writer.writerows(searchedPhones)