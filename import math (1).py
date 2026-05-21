import math

# Inputs
P_hp = float(input("Enter power (HP): "))
N_input = float(input("Enter input RPM: "))

Z1 = float(input("Enter number of teeth - Gear 1 (pinion, stage 1): "))
Z2 = float(input("Enter number of teeth - Gear 2 (stage 1): "))
Z3 = float(input("Enter number of teeth - Gear 3 (pinion, stage 2): "))
Z4 = float(input("Enter number of teeth - Gear 4 (stage 2): "))

m = float(input("Enter module (mm): "))
Ep = float(input("Enter Young's modulus of pinion (N/mm2): "))
Eg = float(input("Enter Young's modulus of gear (N/mm2): "))
es =float(input("Enter sigma endurance (N/mm2): "))
BHN =float(input("Enter Brinell hardness number : "))

# Shaft Geometry 
len_in  = float(input("Enter input shaft length (mm): "))
len_mid = float(input("Enter intermediate shaft length (mm): "))
len_out = float(input("Enter output shaft length (mm): "))

span_in  = float(input("Enter bearing span on input shaft (mm): "))
span_mid = float(input("Enter bearing span on intermediate shaft (mm): "))
span_out = float(input("Enter bearing span on output shaft (mm): "))

# Gear Positions on Shafts (measured from left bearing) 
pos_g1 = float(input("Enter Gear 1 position on input shaft from left bearing (mm): "))
pos_g2 = float(input("Enter Gear 2 position on intermediate shaft from left bearing (mm): "))
pos_g3 = float(input("Enter Gear 3 position on intermediate shaft from left bearing (mm): "))
pos_g4 = float(input("Enter Gear 4 position on output shaft from left bearing (mm): "))

# Shaft Material 
sigma_y_shaft = float(input("Enter shaft material yield strength (N/mm2): "))

# Key Dimensions 
W_in  = float(input("Enter key width for input shaft (mm): "))
T_in  = float(input("Enter key height for input shaft (mm): "))
W_mid = float(input("Enter key width for intermediate shaft (mm): "))
T_mid = float(input("Enter key height for intermediate shaft (mm): "))
W_out = float(input("Enter key width for output shaft (mm): "))
T_out = float(input("Enter key height for output shaft (mm): "))
L_key = float(input("Enter key length (mm): "))

# Bearing Dimensions 
d_bear_in  = float(input("Enter bearing bore diameter for input shaft (mm): "))
D_bear_in  = float(input("Enter bearing outer diameter for input shaft (mm): "))
B_bear_in  = float(input("Enter bearing width for input shaft (mm): "))

d_bear_mid = float(input("Enter bearing bore diameter for intermediate shaft (mm): "))
D_bear_mid = float(input("Enter bearing outer diameter for intermediate shaft (mm): "))
B_bear_mid = float(input("Enter bearing width for intermediate shaft (mm): "))

d_bear_out = float(input("Enter bearing bore diameter for output shaft (mm): "))
D_bear_out = float(input("Enter bearing outer diameter for output shaft (mm): "))
B_bear_out = float(input("Enter bearing width for output shaft (mm): "))

# Gear Ratios
i1 = Z2 / Z1
i2 = Z4 / Z3
i_total = i1 * i2

# Speeds
N2 = N_input / i1
N3 = N2
N4 = N3 / i2

# Pitch Diameters
d1 = m * Z1
d2 = m * Z2
d3 = m * Z3
d4 = m * Z4

# Face width 
b = m * 10 

# Power conversion
P_watts = P_hp * 745.7

# Tangential Forces (Ft = 60000P / pi x d x N)
Ft1 = (60000 * P_watts ) / (math.pi * d1 * N_input)
Ft2 = (60000 * P_watts ) / (math.pi * d2 * N2)
Ft3 = (60000 * P_watts ) / (math.pi * d3 * N3)
Ft4 = (60000 * P_watts ) / (math.pi * d4 * N4)

# Radial Forces (Fr = Ft x tan(20))
PA = math.radians(20)
Fr1 = Ft1 * math.tan(PA)
Fr2 = Ft2 * math.tan(PA)
Fr3 = Ft3 * math.tan(PA)
Fr4 = Ft4 * math.tan(PA)

# Linear Velocities (V = pi x d x N / 60000)
V1 = (math.pi * d1 * N_input) / 60000
V2 = (math.pi * d2 * N2) / 60000
V3 = (math.pi * d3 * N3) / 60000
V4 = (math.pi * d4 * N4) / 60000

# Velocity Factor (Kv = 3 / 3+v)
Kv1 = 3 / (3 + V1)
Kv2 = 3 / (3 + V2)
Kv3 = 3 / (3 + V3)
Kv4 = 3 / (3 + V4)

# Lewis Form Factor (Ky = 0.48 - 2.85/Z)
Ky1 = 0.48 - (2.85 / Z1)
Ky2 = 0.48 - (2.85 / Z2)
Ky3 = 0.48 - (2.85 / Z3)
Ky4 = 0.48 - (2.85 / Z4)

# Service Factor - medium shocks , full day 
Ks = 1.8


# Bending Strength
sigma_b1 = (Ft1 * Ks) / (Ky1 * Kv1 * b * m)
sigma_b2 = (Ft2 * Ks) / (Ky2 * Kv2 * b * m)
sigma_b3 = (Ft3 * Ks) / (Ky3 * Kv3 * b * m)
sigma_b4 = (Ft4 * Ks) / (Ky4 * Kv4 * b * m)

# Yield Stress
sigma_y1 = sigma_b1 * 1.5
sigma_y2 = sigma_b2 * 1.5
sigma_y3 = sigma_b3 * 1.5
sigma_y4 = sigma_b4 * 1.5

# Deformation Factor
k = 0.111
e = 0.05  # Convert microns to mm
Kd = (k * e) / ((1 / Ep) + (1 / Eg))

# A factor
A1 = Kd * b + Ft1
A2 = Kd * b + Ft2
A3 = Kd * b + Ft3
A4 = Kd * b + Ft4

# Dynamic Load
Pd1 = Ft1 + A1 / (1 + (0.15 / V1) * math.sqrt(A1))
Pd2 = Ft2 + A2 / (1 + (0.15 / V2) * math.sqrt(A2))
Pd3 = Ft3 + A3 / (1 + (0.15 / V3) * math.sqrt(A3))
Pd4 = Ft4 + A4 / (1 + (0.15 / V4) * math.sqrt(A4))

# Endurance load 
Pen1 = es * Ky1 * b * m
Pen2 = es * Ky2 * b * m
Pen3 = es * Ky3 * b * m
Pen4 = es * Ky4 * b * m

# Load stress factor 
Kw = 0.16 * (BHN / 100) ** 2

# Speed factor 
Kn1 = 2 * Z2 / (Z1 + Z2)  # For pinion 
Kn2 = 2 * Z1 / (Z1 + Z2)  # For gear   
Kn3 = 2 * Z4 / (Z3 + Z4)  # For pinion 
Kn4 = 2 * Z3 / (Z3 + Z4)  # For gear   


# Wear load 
Pw1 = Kw * Kn1 * b * d1
Pw2 = Kw * Kn2 * b * d1
Pw3 = Kw * Kn3 * b * d3
Pw4 = Kw * Kn4 * b * d3


# Angular Velocities (rad/s): omega = 2*pi*N / 60 
omega_in  = (2 * math.pi * N_input) / 60
omega_mid = (2 * math.pi * N2)      / 60
omega_out = (2 * math.pi * N4)      / 60

# Shaft Torques (N.mm): T = P/omega * 1000 
Torque_in  = (P_watts / omega_in)  * 1000
Torque_mid = (P_watts / omega_mid) * 1000
Torque_out = (P_watts / omega_out) * 1000

# Input Shaft Reaction Forces:

# Radial plane (using Fr1)
Ra_in_r = Fr1 * (span_in - pos_g1) / span_in   # left bearing reaction
Rb_in_r = Fr1 * pos_g1 / span_in               # right bearing reaction
# Tangential plane (using Ft1)
Ra_in_t = Ft1 * (span_in - pos_g1) / span_in
Rb_in_t = Ft1 * pos_g1 / span_in
# Input Shaft Bending Moments (N.mm): M = Ra * distance 
M_in_r = Ra_in_r * pos_g1      # bending moment in radial plane at gear 1
M_in_t = Ra_in_t * pos_g1      # bending moment in tangential plane at gear 1
# --- Input Shaft Max Combined Bending Moment (N.mm) ---
Mmax_in = math.sqrt(M_in_r**2 + M_in_t**2)



#Intermediate Shaft Reaction Forces:

# Radial plane (two gears: Fr2 at pos_g2, Fr3 at pos_g3)
Ra_mid_r = (Fr2 * (span_mid - pos_g2) - Fr3 * (span_mid - pos_g3)) / span_mid
Rb_mid_r = (Fr2 * pos_g2 - Fr3 * pos_g3) / span_mid
# Tangential plane
Ra_mid_t = (Ft2 * (span_mid - pos_g2) + Ft3 * (span_mid - pos_g3)) / span_mid
Rb_mid_t = (Ft2 * pos_g2 + Ft3 * pos_g3) / span_mid
# Intermediate Shaft Bending Moments (N.mm)
# Check at both gear positions and take the worst case
M_mid_r_g2 = Ra_mid_r * pos_g2                     # BM at gear 2 position
M_mid_r_g3 = Rb_mid_r * (span_mid - pos_g3)        # BM at gear 3 position
Mmax_mid_r = max(abs(M_mid_r_g2), abs(M_mid_r_g3)) # worst case radial
M_mid_t_g2 = Ra_mid_t * pos_g2
M_mid_t_g3 = Rb_mid_t * (span_mid - pos_g3)
Mmax_mid_t = max(abs(M_mid_t_g2), abs(M_mid_t_g3)) # worst case tangential
#Intermediate Shaft Max Combined Bending Moment (N.mm) 
Mmax_mid = math.sqrt(Mmax_mid_r**2 + Mmax_mid_t**2)



# Output Shaft Reaction Forces:

# Radial plane (using Fr4)
Ra_out_r = Fr4 * (span_out - pos_g4) / span_out
Rb_out_r = Fr4 * pos_g4 / span_out
# Tangential plane (using Ft4)
Ra_out_t = Ft4 * (span_out - pos_g4) / span_out
Rb_out_t = Ft4 * pos_g4 / span_out
#  Output Shaft Bending Moments (N.mm) 
M_out_r = Ra_out_r * pos_g4
M_out_t = Ra_out_t * pos_g4
#Output Shaft Max Combined Bending Moment (N.mm)
Mmax_out = math.sqrt(M_out_r**2 + M_out_t**2)



#  Allowable Stresses for Shaft (MPa) 
sigma_allow = sigma_y_shaft / 1.5      # allowable normal stress with SF = 1.5
tau_allow   = sigma_allow * 0.6        # allowable shear stress

#  Nominal Shaft Diameters (mm): rearranged from tau = 16/pi*d^3 * sqrt(M^2+T^2) 
d_in  = ((16 / (math.pi * tau_allow)) * math.sqrt(Mmax_in**2  + Torque_in**2))  ** (1/3)
d_mid = ((16 / (math.pi * tau_allow)) * math.sqrt(Mmax_mid**2 + Torque_mid**2)) ** (1/3)
d_out = ((16 / (math.pi * tau_allow)) * math.sqrt(Mmax_out**2 + Torque_out**2)) ** (1/3)
# Round up to nearest mm
d_in  = math.ceil(d_in)
d_mid = math.ceil(d_mid)
d_out = math.ceil(d_out)

#  Key Stress Analysis 
# Crushing stress: sigma_c = Ft / (T * L_key)
# Shear stress:   tau_key  = Ft / (W * L_key)
sigma_c_k1 = Ft1 / ((T_in  / 2) * L_key)
tau_k1     = Ft1 / (W_in  * L_key)

sigma_c_k2 = Ft2 / ((T_mid / 2) * L_key)
tau_k2     = Ft2 / (W_mid * L_key)

sigma_c_k3 = Ft3 / ((T_mid / 2) * L_key)
tau_k3     = Ft3 / (W_mid * L_key)

sigma_c_k4 = Ft4 / ((T_out / 2) * L_key)
tau_k4     = Ft4 / (W_out * L_key)

#  Bearing Combined Loads (N): F = sqrt(Fr^2 + Ft^2)
F_bear_in_A  = math.sqrt(Ra_in_r**2  + Ra_in_t**2)
F_bear_in_B  = math.sqrt(Rb_in_r**2  + Rb_in_t**2)

F_bear_mid_A = math.sqrt(Ra_mid_r**2 + Ra_mid_t**2)
F_bear_mid_B = math.sqrt(Rb_mid_r**2 + Rb_mid_t**2)

F_bear_out_A = math.sqrt(Ra_out_r**2 + Ra_out_t**2)
F_bear_out_B = math.sqrt(Rb_out_r**2 + Rb_out_t**2)

#  Validation Warnings 
if pos_g1 >= span_in or pos_g1 <= 0:
    print("Warning: Gear 1 position is outside the bearing span on the input shaft.")
if pos_g2 >= span_mid or pos_g2 <= 0:
    print("Warning: Gear 2 position is outside the bearing span on the intermediate shaft.")
if pos_g3 >= span_mid or pos_g3 <= 0:
    print("Warning: Gear 3 position is outside the bearing span on the intermediate shaft.")
if pos_g4 >= span_out or pos_g4 <= 0:
    print("Warning: Gear 4 position is outside the bearing span on the output shaft.")
if span_in > len_in:
    print("Warning: Bearing span is larger than input shaft length.")
if span_mid > len_mid:
    print("Warning: Bearing span is larger than intermediate shaft length.")
if span_out > len_out:
    print("Warning: Bearing span is larger than output shaft length.")

W = 62

# Outputs
print("SECTION 1 - GEARS")
print(f"Total Gear Ratio:  {i_total:.2f}")
print(f"Output Speed:      {N4:.2f} RPM\n")
print("=" * 55)
print(f"{'Parameter':<25} {'Gear1':>6} {'Gear2':>6} {'Gear3':>6} {'Gear4':>6}")
print("=" * 55)
print(f"{'Pitch Diameter (mm)':<25} {d1:>6.2f} {d2:>6.2f} {d3:>6.2f} {d4:>6.2f}")
print(f"{'Velocity (m/s)':<25} {V1:>6.4f} {V2:>6.4f} {V3:>6.4f} {V4:>6.4f}")
print(f"{'Ft (N)':<25} {Ft1:>6.2f} {Ft2:>6.2f} {Ft3:>6.2f} {Ft4:>6.2f}")
print(f"{'Fr (N)':<25} {Fr1:>6.2f} {Fr2:>6.2f} {Fr3:>6.2f} {Fr4:>6.2f}")
print(f"{'Bending Strength (MPa)':<25} {sigma_b1:>6.2f} {sigma_b2:>6.2f} {sigma_b3:>6.2f} {sigma_b4:>6.2f}")
print(f"{'Yield Stress (MPa)':<25} {sigma_y1:>6.2f} {sigma_y2:>6.2f} {sigma_y3:>6.2f} {sigma_y4:>6.2f}")
print(f"{'Dynamic Load Pd (N)':<25} {Pd1:>6.2f} {Pd2:>6.2f} {Pd3:>6.2f} {Pd4:>6.2f}")
print(f"{'Endurance load (N)':<25} {Pen1:>6.2f} {Pen2:>6.2f} {Pen3:>6.2f} {Pen4:>6.2f}")
print(f"{'Wear load (N)':<25} {Pw1:>6.2f} {Pw2:>6.2f} {Pw3:>6.2f} {Pw4:>6.2f}")
print("=" * 55)
print(f"\nDeformation Factor Kd: {Kd:.4f}")

print("\n" + "=" * W)
print("SECTION 2 - SHAFTS")
print("=" * W)
print(f"sigma_allow = {sigma_allow:.2f} MPa,  tau_allow = {tau_allow:.2f} MPa")
print(f"\n{'Parameter':<35} {'Input':>8} {'Interm':>8} {'Output':>8}")
print("-" * W)
print(f"{'Shaft Length (mm)':<35} {len_in:>8.1f} {len_mid:>8.1f} {len_out:>8.1f}")
print(f"{'Bearing Span (mm)':<35} {span_in:>8.1f} {span_mid:>8.1f} {span_out:>8.1f}")
print(f"{'Torque T (N.mm)':<35} {Torque_in:>8.1f} {Torque_mid:>8.1f} {Torque_out:>8.1f}")
print(f"{'Max BM Radial plane (N.mm)':<35} {M_in_r:>8.2f} {Mmax_mid_r:>8.2f} {M_out_r:>8.2f}")
print(f"{'Max BM Tang. plane (N.mm)':<35} {M_in_t:>8.2f} {Mmax_mid_t:>8.2f} {M_out_t:>8.2f}")
print(f"{'Combined Max BM (N.mm)':<35} {Mmax_in:>8.2f} {Mmax_mid:>8.2f} {Mmax_out:>8.2f}")
print(f"{'Nominal Diameter d (mm)':<35} {d_in:>8} {d_mid:>8} {d_out:>8}")

print("\n" + "=" * W)
print("SECTION 3 - KEYS")
print("=" * W)
print(f"Key Length L = {L_key:.1f} mm")
print(f"\n{'Parameter':<30} {'Key1':>7} {'Key2':>7} {'Key3':>7} {'Key4':>7}")
print("-" * W)
print(f"{'Width W (mm)':<30} {W_in:>7.1f} {W_mid:>7.1f} {W_mid:>7.1f} {W_out:>7.1f}")
print(f"{'Height T (mm)':<30} {T_in:>7.1f} {T_mid:>7.1f} {T_mid:>7.1f} {T_out:>7.1f}")
print(f"{'Crushing Stress (MPa)':<30} {sigma_c_k1:>7.3f} {sigma_c_k2:>7.3f} {sigma_c_k3:>7.3f} {sigma_c_k4:>7.3f}")
print(f"{'Shear Stress (MPa)':<30} {tau_k1:>7.3f} {tau_k2:>7.3f} {tau_k3:>7.3f} {tau_k4:>7.3f}")

print("\n" + "=" * W)
print("SECTION 4 - BEARINGS")
print("=" * W)
print(f"\n{'Parameter':<35} {'Input':>8} {'Interm':>8} {'Output':>8}")
print("-" * W)
print(f"{'Bore d (mm)':<35} {d_bear_in:>8.1f} {d_bear_mid:>8.1f} {d_bear_out:>8.1f}")
print(f"{'Outer Diameter D (mm)':<35} {D_bear_in:>8.1f} {D_bear_mid:>8.1f} {D_bear_out:>8.1f}")
print(f"{'Width B (mm)':<35} {B_bear_in:>8.1f} {B_bear_mid:>8.1f} {B_bear_out:>8.1f}")
print(f"{'Bearing A load (N)':<35} {F_bear_in_A:>8.2f} {F_bear_mid_A:>8.2f} {F_bear_out_A:>8.2f}")
print(f"{'Bearing B load (N)':<35} {F_bear_in_B:>8.2f} {F_bear_mid_B:>8.2f} {F_bear_out_B:>8.2f}")
print("=" * W)