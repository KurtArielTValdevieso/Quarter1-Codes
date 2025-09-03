# Function 1: Convert velocity to m/s
def convert_velocity(value, unit):
    """
    Convert velocity to meters per second (m/s)

    Supported units: m/s, ft/s, km/s, mi/s
    """
    if unit == "ft/s":
        value = value * 0.3048
    elif unit == "km/s":
        value = value * 1000
    elif unit == "mi/s":
        value = value * 1609.34
    elif unit == "m/s":
        pass  # already in SI
    else:
        raise ValueError("Unsupported velocity unit")
    return float(value)


# Function 2: Convert acceleration to m/s²
def convert_acceleration(value, unit):
    """
    Convert acceleration to meters per second squared (m/s²)

    Supported units: m/s², ft/s², km/s², mi/s²
    """
    if unit == "ft/s²" or unit == "ft/s^2":
        value = value * 0.3048
    elif unit == "km/s²" or unit == "km/s^2":
        value = value * 1000
    elif unit == "mi/s²" or unit == "mi/s^2":
        value = value * 1609.34
    elif unit == "m/s²" or unit == "m/s^2":
        pass  # already in SI
    else:
        raise ValueError("Unsupported acceleration unit")
    return float(value)


# Function 3: Determine motion type
def motion_type(v, a):
    """
    Determine the type of motion based on velocity and acceleration

    Rules:
    - v > 0 and a = 0 → "Uniform Motion"
    - v > 0 and a > 0 → "Accelerated Motion"
    - v > 0 and a < 0 → "Decelerated Motion"
    - v = 0 → "At Rest"
    """
    if v > 0:
        if a == 0:
            return "Uniform Motion"
        elif a < 0:
            return "Decelerated Motion"
        else:
            return "Accelerated Motion"
    elif v == 0:
        return "At Rest"
    else:
        return "Invalid Motion"  


# --- Main Program ---

# Step 1: Input velocity
v_value = float(input("Enter velocity value: "))
v_unit = input("Enter velocity unit (m/s, ft/s, km/s, mi/s): ")

# Step 2: Input acceleration
a_value = float(input("Enter acceleration value: "))
a_unit = input("Enter acceleration unit (m/s², ft/s², km/s², mi/s²): ")

# Step 3: Convert to SI units
v_si = convert_velocity(v_value, v_unit)
a_si = convert_acceleration(a_value, a_unit)

# Step 4: Determine motion type
motion = motion_type(v_si, a_si)

# Step 5: Display results
print("\n--- Results ---")
print(f"Velocity = {v_si:.3f} m/s")
print(f"Acceleration = {a_si:.3f} m/s²")
print(f"Motion Type = {motion}")
