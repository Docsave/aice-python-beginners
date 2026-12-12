#nested_on_african_cities
cities = {
        "Lagos":{
            "country": "Nigeria",
            "population": 250000000,
            "continent": "Africa"
        },
        "Accra":{
            "country": "Ghana",
            "population": 80000000,
            "continent": "Africa"
        },
        "Nairobi":{
            "country": "Kenya",
            "population": 68000000,
            "continent": "Africa"
        }
}

#initializing total
total_population = 0

for city, details in cities.items():
    print(f"City: {city} | Country: {details['country']} | Population: {details['population']} | Continent: {details['continent']}")

    total_population += details['population']
    print("\nTotal population:", f"{total_population:,}")
    
            

