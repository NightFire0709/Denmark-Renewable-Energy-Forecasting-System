# MINI PROJECT 1: SOLAR POWER CALCULATOR
# Denmark Renewable Project

# Solar Panel characteristics

panel_area = 2.0  # sqaure metres
solar_irradiance = 500  # watts per square metre
efficiency = 0.15  # efficiency in fractional form

# Solar power formula

solar_power = panel_area * solar_irradiance * efficiency

# Display

print("SOLAR POWER CALCULATOR")
print("======================")

print("Panel area:",panel_area,"m^2")
print("Solar irradiance:",solar_irradiance,"W/m^2")
print("efficiency:",efficiency * 100,"%")

print("======================")
print("Estimated power:", solar_power,"W")