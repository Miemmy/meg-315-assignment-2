import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import CoolProp.CoolProp as CP

# --- 1. Define Cycle Parameters ---
fluid = 'Water'
P_high = 30e5  # 30 bar in Pascals
P_low = 0.04e5 # 0.04 bar in Pascals

# Calculate State Points using CoolProp
# State 1: Saturated Liquid at P_high (Boiler inlet)
T1 = CP.PropsSI('T', 'P', P_high, 'Q', 0, fluid)
s1 = CP.PropsSI('S', 'P', P_high, 'Q', 0, fluid)
v1 = CP.PropsSI('V', 'P', P_high, 'Q', 0, fluid)

# State 2: Saturated Vapor at P_high (Turbine inlet)
T2 = T1 # Isothermal phase change
s2 = CP.PropsSI('S', 'P', P_high, 'Q', 1, fluid)
v2 = CP.PropsSI('V', 'P', P_high, 'Q', 1, fluid)

# State 3: Wet mixture at P_low after Isentropic Expansion (Condenser inlet)
s3 = s2
T3 = CP.PropsSI('T', 'P', P_low, 'Q', 0, fluid) # Saturation temp at P_low
v3 = CP.PropsSI('V', 'P', P_low, 'S', s3, fluid)
P3 = P_low

# State 4: Wet mixture at P_low after Isothermal Condensation (Compressor inlet)
s4 = s1
T4 = T3
v4 = CP.PropsSI('V', 'P', P_low, 'S', s4, fluid)
P4 = P_low

# Assemble arrays for plotting the cycle
s_cycle = [s1, s2, s3, s4, s1]
T_cycle = [T1, T2, T3, T4, T1]
P_cycle = [P_high, P_high, P3, P4, P_high]
v_cycle = [v1, v2, v3, v4, v1]

# --- 2. Generate Vapor Dome Data ---
# Get critical point properties to cap the dome
T_crit = CP.PropsSI('Tcrit', fluid)
T_trip = CP.PropsSI('Tmin', fluid) + 10 # Slightly above triple point for plotting

# Generate temperature range for the dome
T_dome = np.linspace(T_trip, T_crit, 100)

s_liq, s_vap, v_liq, v_vap, P_dome = [], [], [], [], []

for T in T_dome:
    P_sat = CP.PropsSI('P', 'T', T, 'Q', 0, fluid)
    P_dome.append(P_sat)
    s_liq.append(CP.PropsSI('S', 'T', T, 'Q', 0, fluid))
    s_vap.append(CP.PropsSI('S', 'T', T, 'Q', 1, fluid))
    v_liq.append(CP.PropsSI('V', 'T', T, 'Q', 0, fluid))
    v_vap.append(CP.PropsSI('V', 'T', T, 'Q', 1, fluid))

# Combine liquid and vapor curves for continuous lines
s_dome = s_liq + s_vap[::-1]
T_dome_full = list(T_dome) + list(T_dome)[::-1]
v_dome = v_liq + v_vap[::-1]
P_dome_full = P_dome + P_dome[::-1]

# --- 3. Set Up the Figure and Subplots ---
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(18, 5))
fig.suptitle('Data Visualization of a Carnot Vapor Cycle (Steam)', fontsize=16, fontweight='bold')

# --- Subplot 1: Schematic of the Cycle ---
ax1.set_title('Plant Schematic')
ax1.axis('off')
ax1.set_xlim(0, 10)
ax1.set_ylim(0, 10)

# Boiler
ax1.add_patch(patches.Rectangle((2, 6), 2, 2, facecolor='red', alpha=0.5, edgecolor='black', lw=2))
ax1.text(3, 7, 'Boiler\n(1-2)', ha='center', va='center', fontweight='bold')

# Expander / Turbine
ax1.add_patch(patches.Polygon([[7, 8], [9, 7], [9, 5], [7, 4]], facecolor='orange', alpha=0.5, edgecolor='black', lw=2))
ax1.text(8, 6, 'Expander\n(2-3)', ha='center', va='center', fontweight='bold')

# Condenser
ax1.add_patch(patches.Rectangle((6, 1), 2, 2, facecolor='blue', alpha=0.5, edgecolor='black', lw=2))
ax1.text(7, 2, 'Condenser\n(3-4)', ha='center', va='center', fontweight='bold')

# Compressor
ax1.add_patch(patches.Polygon([[3, 1], [1, 2], [1, 4], [3, 5]], facecolor='purple', alpha=0.5, edgecolor='black', lw=2))
ax1.text(2, 3, 'Compressor\n(4-1)', ha='center', va='center', fontweight='bold')

# Connecting Lines and Arrows
arrow_props = dict(facecolor='black', shrink=0.05, width=1.5, headwidth=8)
ax1.annotate('', xy