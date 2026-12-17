import area

acres = float(input("Land area in acres: "))
gunthas = area.acres_to_gunthas(acres)
print(f"{acres:g} acres = {gunthas:g} gunthas")

value = float(input("Land area in gunthas: "))
print(f"{value:g} gunthas = {area.gunthas_to_acres(value):g} acres")
