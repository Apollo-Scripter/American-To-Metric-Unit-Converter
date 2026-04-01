
#386743ebcd26a3eac8438160cdee96e1
print("American to Metric unit converter\n\n")

unit_1 = input("Original unit: ")

#-------------------------------------------------------------------------------

if unit_1 in ["inch", "inches", "in"]:
    unit_2 = input("Convert to: ")
    if unit_2 in ["mm", "millimeter", "millimeters"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 25.4
        print(f"\n{new_measurement}mm")
        exit()
        
    elif unit_2 in ["cm", "centimeters", "centimeter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 2.54
        print(f"\n{new_measurement}cm")
        exit()
        
    elif unit_2 in ["m", "meters", "meter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 0.0254
        print(f"\n{new_measurement}m")
        exit()
    
    elif unit_2 in ["ki", "kilometers", "kilometer"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 0.0000254
        print(f"\n{new_measurement}ki")
        exit()

#-------------------------------------------------------------------------------

elif unit_1 in ["ft", "feet", "foot"]:
    unit_2 = input("Convert to: ")
    if unit_2 in ["mm", "millimeter", "millimeters"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 304.8
        print(f"\n{new_measurement}mm")
        exit()
        
    elif unit_2 in ["cm", "centimeters", "centimeter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 30.48
        print(f"\n{new_measurement}cm")
        exit()
    
    elif unit_2 in ["m", "meters", "meter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 0.3048
        print(f"\n{new_measurement}m")
        exit()
    
    elif unit_2 in ["ki", "kilometers", "kilometer"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 0.0003048
        print(f"\n{new_measurement}ki")
        exit()

#-------------------------------------------------------------------------------

elif unit_1 in ["yards", "yard", "yrd"]:
    unit_2 = input("Convert to: ")
    if unit_2 in ["mm", "millimeter", "millimeters"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 914.4
        print(f"\n{new_measurement}mm")
        exit()
        
    elif unit_2 in ["cm", "centimeters", "centimeter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 91.44
        print(f"\n{new_measurement}cm")
        exit()
    
    elif unit_2 in ["m", "meters", "meter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 0.9144
        print(f"\n{new_measurement}m")
        exit()
    
    elif unit_2 in ["ki", "kilometers", "kilometer"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 0.0009144
        print(f"\n{new_measurement}ki")
        exit()

#-------------------------------------------------------------------------------

elif unit_1 in ["mile", "miles", "mi"]:
    unit_2 = input("Convert to: ")
    if unit_2 in ["mm", "millimeter", "millimeters"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 1609344
        print(f"\n{new_measurement}mm")
        exit()
    
    elif unit_2 in ["cm", "centimeters", "centimeter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 160934.4
        print(f"\n{new_measurement}cm")
        exit()
    
    elif unit_2 in ["m", "meters", "meter"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 1609.34
        print(f"\n{new_measurement}m")
        exit()
    
    elif unit_2 in ["ki", "kilometers", "kilometer"]:
        measurement_1 = float(input("Measurement in original unit: "))
        new_measurement = measurement_1 * 1.60934
        print(f"\n{new_measurement}ki")
        exit()

else:
    print("Operator error")
    print("Try again")
    exit()
