states_capital = {
        "state": "Abia",
        }

print(states_capital)
#print(f"{states_capital["state"]} -> {states_capital["capital"]}")

#adding two update
states_capital["capital"] = "Umuahia"
states_capital["region"] = "South east"

print(states_capital)

#updating existing
states_capital["state"] = "Akwa Ibom"
states_capital["capital"] = "Uyo"
states_capital["region"] = "Nigeria"

print(states_capital.pop("region"))

print("ethnic" in states_capital)
