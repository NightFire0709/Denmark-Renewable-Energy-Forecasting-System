# MINI PROJECT 2: WIND POWER CALCULATOR
# # Denmark Renewable Project

# Wind turbine parameters

air_density = 1.225
rotor_area = 50
wind_speed = 8

# Calculate theoretical power in the wind

wind_power = (
    0.5
    * air_density
    * rotor_area
    * wind_speed**3
)

# Display results

print("WIND POWER CALCULATOR")
print("=====================")

print("Air density:", air_density, "kg/m^3")
print("Rotor area:", rotor_area, "m^2")
print("Wind speed:", wind_speed, "m/s")

print("====================")
print("Theoretical wind power:", round(wind_power, 2), "W")
print("Theoretical wind power:", round(wind_power / 1000, 2), "kW")