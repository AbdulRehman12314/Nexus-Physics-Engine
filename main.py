import math
import re

# --- PRO-LEVEL UNIT PARSER (The Brain) ---
def get_val(prompt, default_unit):
    try:
        user_input = input(f"{prompt} (Standard is {default_unit}): ").strip().lower()
        # Regex update: handles decimals and scientific notation like 6.4e6
        match = re.match(r"([0-9\.\-eE]+)\s*([a-zA-Z/]*)", user_input)

        if not match:
            print("⚠️ Input error! Defaulting to 0.0")
            return 0.0

        val = float(match.group(1))
        unit = match.group(2) if match.group(2) else default_unit

        conversions = {
            'cm': 0.01, 'km': 1000, 'mm': 0.001,
            'g': 0.001, 'min': 60, 'hr': 3600,
            'km/h': 1/3.6, 'cm2': 0.0001, 'mm2': 0.000001
        }

        if unit in conversions and unit != default_unit:
            converted_val = val * conversions[unit]
            print(f"   [ NOTE: {val} {unit} -> {converted_val} {default_unit} ] ✅")
            return converted_val
        return val
    except Exception as e:
        print(f"⚠️ Error parsing input: {e}")
        return 0.0

# Universal Output Template for Federal Board
def show_output(given, find, formula, calculation, result):
    print("\n" + "="*45)
    print(f"GIVEN DATA:  {given}")
    print(f"TO FIND:     {find}")
    print(f"FORMULA:     {formula}")
    print(f"CALCULATION: {calculation}")
    print(f"RESULT:      {result}")
    print("="*45)

# --- CHAPTER 2: KINEMATICS FUNCTIONS ---

def solve_speed():
    s = get_val("Enter the value for Distance (m): ", "m")
    t = get_val("Enter the value for Time (s): ", "s")
    show_output(f"s={s}, t={t}", "Speed (v)", "v = s/t", f"v = {s}/{t}", f"{s/t} m/s")

def solve_velocity():
    d = get_val("Enter the value for Displacement (m): ", "m")
    t = get_val("Enter the value for Time (s): ", "s")
    show_output(f"d={d}, t={t}", "Velocity (v)", "v = d/t", f"v = {d}/{t}", f"{d/t} m/s")

def solve_acceleration():
    vi = get_val("Enter the value for vi (m/s): ", "m/s")
    vf = get_val("Enter the value for vf (m/s): ", "m/s")
    t = get_val("Enter the value for Time (s): ", "s")
    show_output(f"vi={vi}, vf={vf}, t={t}", "Accel (a)", "a = (vf-vi)/t", f"a = ({vf}-{vi})/{t}", f"{(vf-vi)/t} m/s²")

def solve_1st_eq():
    vi = get_val("Enter the value for vi (m/s): ", "m/s")
    a = get_val("Enter the value for Acceleration (m/s²): ", "m/s²")
    t = get_val("Enter the value for Time (s): ", "s")
    show_output(f"vi={vi}, a={a}, t={t}", "vf", "vf = vi + at", f"vf = {vi} + ({a}*{t})", f"{vi+(a*t)} m/s")

def solve_2nd_eq():
    vi = get_val("Enter the value for vi (m/s): ", "m/s")
    a = get_val("Enter the value for Acceleration (m/s²): ", "m/s²")
    t = get_val("Enter the value for Time (s): ", "s")
    res = (vi*t) + (0.5*a*t**2)
    show_output(f"vi={vi}, a={a}, t={t}", "Distance (S)", "S = vit + 1/2at²", f"S = ({vi}*{t}) + (0.5*{a}*{t}²)", f"{res} m")

def solve_3rd_eq():
    vi = get_val("Enter the value for vi (m/s): ", "m/s")
    vf = get_val("Enter the value for vf (m/s): ", "m/s")
    a = get_val("Enter the value for Acceleration (m/s²): ", "m/s²")
    res = (vf**2 - vi**2) / (2*a)
    show_output(f"vi={vi}, vf={vf}, a={a}", "Distance (S)", "S = (vf²-vi²)/2a", f"S = ({vf}²-{vi}²)/(2*{a})", f"{res} m")

def solve_avg_speed():
    ts = get_val("Enter the value for Distance (m): ", "m")
    tt = get_val("Enter the value for Time (s): ", "s")
    show_output(f"S={ts}, t={tt}", "Avg Speed", "Vav = S/t", f"Vav = {ts}/{tt}", f"{ts/tt} m/s")

def solve_avg_velocity():
    vi = get_val("Enter the value for vi (m/s): ", "m/s")
    vf = get_val("Enter the value for vf (m/s): ", "m/s")
    show_output(f"vi={vi}, vf={vf}", "Avg Velocity", "Vav = (vi+vf)/2", f"Vav = ({vi}+{vf})/2", f"{(vi+vf)/2} m/s")

# --- CHAPTER 3 & 4: DYNAMICS FUNCTIONS ---

def solve_force():
    m = get_val("Enter the value for Mass (kg): ", "kg")
    a = get_val("Enter the value for Acceleration (m/s²):", "m/s²")
    show_output(f"m={m}, a={a}", "Force (F)", "F = ma", f"F = {m}*{a}", f"{m*a} N")

def solve_weight():
    m = get_val("Enter the value for Mass (kg): ", "kg")
    show_output(f"m={m}, g=10", "Weight (w)", "w = mg", f"w = {m}*10", f"{m*10} N")

def solve_momentum():
    m = get_val("Enter the value for Mass (kg): ", "kg")
    v = get_val("Enter the value for velocity (m/s): ", "m/s")
    show_output(f"m={m}, v={v}", "Momentum (P)", "P = mv", f"P = {m}*{v}", f"{m*v} kgm/s")

def solve_force_momentum():
    pi = get_val("Enter the value for Pi (m/s): ", "m/s")
    pf = get_val("Enter the value for Pf (m/s): ", "m/s")
    t = get_val("Enter the value for Time (s): ", "s")
    show_output(f"Pi={pi}, Pf={pf}, t={t}", "Force (F)", "F = (Pf-Pi)/t", f"F = ({pf}-{pi})/{t}", f"{(pf-pi)/t} N")

def solve_centripetal():
    m = get_val("Enter the value for Mass (kg): ", "kg")
    v = get_val("Enter the value for velocity (m/s): ", "m/s")
    r = get_val("Enter the value for Radius (m): ", "m")
    res = (m * v**2) / r
    show_output(f"m={m}, v={v}, r={r}", "Fc", "Fc = mv²/r", f"Fc = ({m}*{v}²)/{r}", f"{res} N")

def solve_friction():
    mu = get_val("Enter Coefficient of Friction (mu): ", "")
    m = get_val("Enter Mass of the object in kg (m): ", "kg")
    show_output(f"mu={mu}, m={m}", "Friction (fs)", "fs = mu*m*g", f"fs = {mu}*{m}*10", f"{mu*m*10} N")

def solve_torque():
    f = get_val("Enter the value for Force (N): ", "N")
    d = get_val("Enter the value for distance (m): ", "m")
    show_output(f"F={f}, d={d}", "Torque (T)", "T = F*d", f"T = {f}*{d}", f"{f*d} Nm")

def solve_magnetic_field_wire():
    i = get_val("Enter the value for Current (A)", "A")
    r = get_val("Enter the value for Distance/Radius (m)", "m")
    if r <= 0:
        print("⚠️ Industry Rule: Distance 'r' must be greater than 0 to avoid Infinity.")
        return
    uo = 4 * math.pi * 1e-7
    b = (uo * i) / (2 * math.pi * r)
    show_output(f"I={i}A, r={r}m", "Magnetic Field (B)", "B = (μo * I) / (2πr)", f"B = (4π×10⁻⁷ * {i}) / (2 * π * {r})", f"{b:.2e} Tesla (T)")
# --- CHAPTER 5-8: MATTER & ENERGY FUNCTIONS ---

def solve_orbital_velocity():
    r = get_val("Enter the value for Radius (m): ", "m")
    t = get_val("Enter the value for Time (s): ", "s")
    v = (2 * math.pi * r) / t
    show_output(f"r={r}, t={t}", "Orbital Vel", "v = 2πr/t", f"v = (2*3.14*{r})/{t}", f"{v} m/s")

def solve_work():
    f = get_val("Enter the value for Force (N): ", "N")
    d = get_val("Enter the value for Distance (m): ", "m")
    show_output(f"F={f}, d={d}", "Work (W)", "W = Fd", f"W = {f}*{d}", f"{f*d} J")

def solve_Kinetic_energy():
    m = get_val("Enter the value for Mass (kg): ", "kg")
    v = get_val("Enter the value for Velocity (m/s): ", "m/s")
    show_output(f"m={m}, v={v}", "K.E", "K.E = 1/2mv²", f"K.E = 0.5*{m}*{v}²", f"{0.5*m*v**2} J")

def solve_Potantial_energy():
    m = get_val("Enter the value for Mass (kg): ", "kg")
    h = get_val("Enter the value for Height (m): ", "m")
    show_output(f"m={m}, h={h}, g=10", "P.E", "P.E = mgh", f"P.E = {m}*10*{h}", f"{m*10*h} J")

def solve_efficiency():
    output = get_val("Enter the value for Output Energy (J)", "J")
    input = get_val("Enter the value for Input Energy (J)", "J")
    if input == 0: return
    eff = (output / input) * 100
    if eff > 100:
        print("⚠️ Warning: Efficiency > 100% violates Laws of Thermodynamics!")
    show_output(f"Out={output}, In={input}", "Efficiency", "(Out/In)*100", f"({output}/{input})*100", f"{eff:.2f}%")

def solve_power():
    w = get_val("Enter the value for Work (J): ", "J")
    t = get_val("Enter the value for Time (s): ", "s")
    show_output(f"W={w}, t={t}", "Power (P)", "P = W/t", f"P = {w}/{t}", f"{w/t} Watt")

def solve_density():
    m = get_val("Enter the value for Mass (kg): ", "kg")
    v = get_val("Enter the value for Volume (m³): ", "m³")
    show_output(f"m={m}, V={v}", "Density", "rho = m/V", f"rho = {m}/{v}", f"{m/v} kg/m³")

def solve_pressure():
    f = get_val("Enter the value for Force (N)", "N")
    area = get_val("Enter the vlaue for Area  (m²)", "m²")
    if area == 0:
        print("⚠️ Error: Area cannot be zero.")
        return
    show_output(f"F={f}N, A={area}m²", "Pressure (P)", "P = F/A", f"P = {f}/{area}", f"{f/area:.2f} Pa")

def solve_liq_pressure():
    ρ = get_val("Enter the value for Density (kg/m³)", "kg/m³")
    h = get_val("Enter the vlaue for Height (m)", "m")
    res = ρ * 10 * h # g = 10
    show_output(f"ρ={ρ}, h={h}, g=10", "Liquid Pressure", "P = ρgh", f"P = {ρ}*10*{h}", f"{res:.2f} Pa")
# --- MAIN ENGINE ---

def main():
    while True:
        print("\n" + " ╔" + "═" * 58 + "╗")
        print(f" ║{'N E X U S   P H Y S I C S   E N G I N E':^58}║")
        print(f" ║{'[ System Version 2.0.4 ]':^58}║")
        print(" ╚" + "═" * 58 + "╝")

        print(f" ⚡ STATUS: ACTIVE | ⚙️ ENGINE: SI-STANDARD | 🛡️ SAFETY: ON")
        print(" 💡 TIP: You can enter values like '20cm' or '5km/h' directly.")
        print(" ─" * 60)

        # Organized by Logical Modules
        print(f"  {'◈ KINEMATICS MODULE':<28} ◈ DYNAMICS & FORCE")
        print(f"  {'  01. Speed':<28}   09. Force (F=ma)")
        print(f"  {'  02. Velocity':<28}   10. Weight (W=mg)")
        print(f"  {'  03. Acceleration':<28}   11. Momentum (p=mv)")
        print(f"  {'  04. 1st Eq. of Motion':<28}   12. Force-Momentum")
        print(f"  {'  05. 2nd Eq. of Motion':<28}   13. Centripetal Force")
        print(f"  {'  06. 3rd Eq. of Motion':<28}   14. Friction (fs)")
        print(f"  {'  07. Average Speed':<28}   15. Torque (τ)")
        print(f"  {'  08. Average Velocity':<28}   16. Magnetic Field")

        print("\n" + f"  {'◈ ENERGY & ORBITS':<28} ◈ MATTER & FLUIDS")
        print(f"  {'  17. Orbital Velocity':<28}   21. Efficiency (%)")
        print(f"  {'  18. Work Done (W)':<28}   22. Power (P)")
        print(f"  {'  19. Kinetic Energy':<28}   23. Density (ρ)")
        print(f"  {'  20. Potential Energy':<28}   24. Pressure (P)")
        print(f"  {' ':<28}   25. Liquid Pressure")

        print(" ─" * 60)
        print(f" {'[ 0 ] SHUT DOWN SYSTEM':^58}")
        print(" ═" * 30)

        choice = input("\n 📥 NEXUS_PRO > Select Service ID: ").strip()

        # Mapping choices to functions
        if choice == '1': solve_speed()
        elif choice == '2': solve_velocity()
        elif choice == '3': solve_acceleration()
        elif choice == '4': solve_1st_eq()
        elif choice == '5': solve_2nd_eq()
        elif choice == '6': solve_3rd_eq()
        elif choice == '7': solve_avg_speed()
        elif choice == '8': solve_avg_velocity()
        elif choice == '9': solve_force()
        elif choice == '10': solve_weight()
        elif choice == '11': solve_momentum()
        elif choice == '12': solve_force_momentum()
        elif choice == '13': solve_centripetal()
        elif choice == '14': solve_friction()
        elif choice == '15': solve_torque()
        elif choice == '16': solve_magnetic_field_wire()
        elif choice == '17': solve_orbital_velocity()
        elif choice == '18': solve_work()
        elif choice == '19': solve_Kinetic_energy()
        elif choice == '20': solve_Potantial_energy()
        elif choice == '21': solve_efficiency()
        elif choice == '22': solve_power()
        elif choice == '23': solve_density()
        elif choice == '24': solve_pressure()
        elif choice == '25': solve_liq_pressure()
        elif choice == '0':
            print("\n" + "═" * 60)
            print(f" {'✨ TERMINATING ENGINE SESSION... ✨':^58}")
            print(" ═" * 30)
            print(f" {'🚀 LOGGED OFF SUCCESSFULLY.':^58}")
            print(f" {'👋 PHYSICS IS THE POETRY OF THE UNIVERSE.':^58}")
            print("═" * 60 + "\n")
            break
        else:
            print("\n ❌ ALERT: Invalid Service ID. Please enter 0-25.")

if __name__ == "__main__":
    main()
