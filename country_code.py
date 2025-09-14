country_code={
    "India":"0024",
    "Australia":"0067",
    "Nepal":"0097",
}

print("country code for India")
print(country_code.get("India","Not found"))

print("country code for Japan")
print(country_code.get("Japan","Not found"))

print("country code for Nepal")
print(country_code.get("Nepal","Not found"))
