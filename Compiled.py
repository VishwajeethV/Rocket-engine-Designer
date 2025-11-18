PC = float(input("Enter chamber pressure in pascals: "))
PE = float(input("Enter exit pressure in pascals: "))
VC = float(input("Enter chamber volume in cubic meters: "))
tR = float(input("Enter residence time in seconds: "))
Ru = 8.314  # J/(kmol·K), universal gas constant
M_bar = float(input("Enter average molar mass of the gas in kg/mol: "))
TC = float(input("Enter temperature in kelvins: "))
R = 0  # specific gas constant in J/(kg·K) for exhaust gas
gamma = float(input("Enter specific heat ratio (gamma) of the gas: "))
mass_dot = 0 #Mass flow rate variable
ve = 0 #Exit velocity variable


calc = input("Do you want to calculate mass flow rate? (yes/no): ").strip().lower()
if calc == "yes":
#mass_dot(PC, VC, tR, R, TC)
    R = Ru / M_bar  # specific gas constant in J/(kg·K) for exhaust gas
    mass_dot = (PC * VC) / (tR * R * TC)
    print(f"The mass flow rate is {mass_dot} kg/s")
else:
    print("Mass flow rate calculation skipped.")

calc = input("Do you want to calculate exit velocity? (yes/no): ").strip().lower()

if calc == "yes":
    #exit_velocity(PC, TC, gamma, R, PE)
    R = Ru / M_bar  # specific gas constant in J/(kg·K) for exhaust gas
    ve = (((2 * gamma * R * TC) / (gamma - 1)) * (1 - ((PE / PC) ** ((gamma - 1) / gamma)))) ** 0.5
    print(f"The exit velocity is {ve} m/s")
else:
    print("Mass flow rate calculation skipped.")
    
calc = input("Do you want to calculate thrust? (yes/no): ").strip().lower()
if calc == "yes":
    thrust = mass_dot * ve
    thrust_kgf = thrust / 9.807  #Newtons to kilogram-force
    print(f"The thrust is {thrust} N or {thrust_kgf} kgf")
else:
    print("Thrust calculation skipped.")
    
calc = input("Do you want to calculate specific impulse? (yes/no): ").strip().lower()
if calc == "yes":
    Isp = ve / 9.807  #Specific impulse in seconds
    print(f"The specific impulse is {Isp} seconds")
else:
    print("Specific impulse calculation skipped.")
    
calc = input("Do you want to calculate characteristic velocity? (yes/no): ").strip().lower()
if calc == "yes":
    c_star = (PC * VC) / mass_dot
    print(f"The characteristic velocity is {c_star} m/s")
else:
    print("Characteristic velocity calculation skipped.")
    
calc = input("Do you want to calculate thrust coefficient? (yes/no): ").strip().lower()
if calc == "yes":
    Cf = thrust / (PC * At)
    print(f"The thrust coefficient is {Cf}")
else:
    print("Thrust coefficient calculation skipped.")
    
calc = input("Do you want to calculate throat area? (yes/no): ").strip().lower()
if calc == "yes":
    At = (mass_dot / PC) * ( (   (  (R * TC) / gamma  )  *  (   ( ( (gamma + 1) / 2 ) )  **  ( (gamma+1) / (gamma-1) )  ) )**0.5 )
    Atmm = At * 1e6  #Throat area in mm^2
    Atcm = At * 1e4  #Throat area in cm^2
    print(f"The throat area is {At} m^2 or {Atcm} cm^2 or {Atmm} mm^2")
else:
    print("Throat area calculation skipped.")
    
calc = input("Do you want to calculate throat radius? (yes/no): ").strip().lower()

if calc == "yes":
    from math import pi
    Rt = ( (At/ (pi) ) ** 0.5)
    Rtmm = Rt * 1e3  #Throat radius in mm
    Rtcm = Rt * 1e2  #Throat radius in cm
    print(f"The throat radius is {Rt} m or {Rtcm} cm or {Rtmm} mm")
else:
    print("Throat radius calculation skipped")
    
calc = input("Do you want to calculate nozzle exit area? (yes/no): ").strip().lower()
if calc == "yes":
    Ae = (mass_dot * ve) / PE  #Nozzle exit area calculation
    print(f"The nozzle exit area is {Ae} m^2")
else:
    print("Nozzle exit area calculation skipped.")
    
calc = input("Do you want to calculate nozzle exit radius? (yes/no): ").strip().lower()
if calc == "yes":
    from math import pi
    Re = ( (Ae/ (pi) ) ** 0.5)
    Remm = Re * 1e3  #Nozzle exit radius in mm
    Recm = Re * 1e2  #Nozzle exit radius in cm
    print(f"The nozzle exit radius is {Re} m or {Recm} cm or {Remm} mm")
else:
    print("Nozzle exit radius calculation skipped")
    
calc = input("Do you want to calculate expansion ratio? (yes/no): ").strip().lower()
if calc == "yes":  
    expansion_ratio = Ae / At
    print(f"The expansion ratio is {expansion_ratio}")
else:
    print("Expansion ratio calculation skipped.")
    
calc = input("Do you want to calculate nozzle length? (yes/no): ").strip().lower()
if calc == "yes":
    from math import tan, degrees, radians
    angle = float(input("Enter the nozzle half-angle in degrees: "))
    nozzle_length = (Re - Rt) / tan(angle)  #Nozzle length calculation
    print(f"The nozzle length is {nozzle_length} m")
else:
    print("Nozzle length calculation skipped.")
    