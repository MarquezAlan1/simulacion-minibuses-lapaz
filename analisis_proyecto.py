import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

df = pd.read_csv("data/experimento_lapaz.csv", skiprows=6)
df.columns = [c.strip() for c in df.columns]
df = df.rename(columns={
    "[run number]": "run",
    "[step]": "step",
    "velocidad-promedio-kmh": "vel_kmh",
    "tiempo-cruce-min": "tiempo_min",
    "flujo-vehicular-hora": "flujo_h",
    "pct-detenidos": "pct_det"
})

final = df.sort_values(["run", "step"]).groupby("run").tail(1).copy()
final["prob_parada_informal"] = final["prob_parada_informal"].round(2)

resumen = final.groupby(["modo_paradas_fijas?", "prob_parada_informal"]).agg(
    n_corridas=("vel_kmh", "count"),
    vel_media=("vel_kmh", "mean"),
    vel_std=("vel_kmh", "std"),
    tiempo_media=("tiempo_min", "mean"),
    tiempo_std=("tiempo_min", "std"),
    flujo_media=("flujo_h", "mean"),
    detenidos_media=("pct_det", "mean")
).reset_index()

print("=== TABLA RESUMEN DE ESCENARIOS ===")
print(resumen.to_string(index=False))

probs_disponibles = sorted(final["prob_parada_informal"].unique())
prob_obj = 0.15 if 0.15 in probs_disponibles else min(probs_disponibles, key=lambda x: abs(x - 0.15))

base = final[(final["modo_paradas_fijas?"] == False) & (final["prob_parada_informal"] == prob_obj)]
mejora = final[(final["modo_paradas_fijas?"] == True) & (final["prob_parada_informal"] == prob_obj)]

vel_real_ref = 16.5
print(f"\n=== VALIDACION ESTADISTICA (LINEA BASE prob={prob_obj} VS REFERENCIA {vel_real_ref} km/h) ===")
if len(base) >= 2 and base["vel_kmh"].std() > 0:
    t_stat, p_val = stats.ttest_1samp(base["vel_kmh"], vel_real_ref)
    error_rel = abs(base["vel_kmh"].mean() - vel_real_ref) / vel_real_ref * 100
    print(f"N = {len(base)} | Media simulada: {base['vel_kmh'].mean():.2f} km/h | Std: {base['vel_kmh'].std():.2f}")
    print(f"Error relativo porcentual: {error_rel:.2f}%")
    print(f"Prueba t (1 muestra): t = {t_stat:.4f}, p-valor = {p_val:.4f}")
else:
    print("Muestra insuficiente para prueba t en la linea base.")

print(f"\n=== PRUEBA DE HIPOTESIS: PARADAS INFORMALES VS PARADAS FIJAS (prob={prob_obj}) ===")
if len(base) >= 2 and len(mejora) >= 2:
    t_esc, p_esc = stats.ttest_ind(mejora["vel_kmh"], base["vel_kmh"], equal_var=False)
    mejora_pct_vel = (mejora["vel_kmh"].mean() - base["vel_kmh"].mean()) / base["vel_kmh"].mean() * 100
    reduccion_tiempo = (base["tiempo_min"].mean() - mejora["tiempo_min"].mean()) / base["tiempo_min"].mean() * 100
    print(f"Velocidad Base: {base['vel_kmh'].mean():.2f} km/h -> Mejora: {mejora['vel_kmh'].mean():.2f} km/h ({mejora_pct_vel:+.1f}%)")
    print(f"Tiempo cruce Base: {base['tiempo_min'].mean():.2f} min -> Mejora: {mejora['tiempo_min'].mean():.2f} min ({-reduccion_tiempo:+.1f}%)")
    print(f"Prueba t dos muestras: t = {t_esc:.4f}, p-valor = {p_esc:.6f}")
else:
    print("Muestra insuficiente para comparar escenarios.")

plt.figure(figsize=(8, 4.5))
for modo, grp in resumen.groupby("modo_paradas_fijas?"):
    etiqueta = "Paradas Fijas / Bahias (Mejora)" if modo else "Paradas Informales (Actual)"
    plt.errorbar(grp["prob_parada_informal"], grp["vel_media"], yerr=grp["vel_std"], fmt="o-", capsize=4, label=etiqueta)
plt.axhline(vel_real_ref, color="red", linestyle="--", label=f"Referencia ({vel_real_ref} km/h)")
plt.xlabel("Probabilidad de demanda de parada")
plt.ylabel("Velocidad promedio (km/h)")
plt.title("Impacto de Paradas Informales vs. Paradas Fijas en La Paz")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica_velocidad_escenarios.png", dpi=150)
plt.close()

plt.figure(figsize=(8, 4.5))
for modo, grp in resumen.groupby("modo_paradas_fijas?"):
    etiqueta = "Paradas Fijas / Bahias (Mejora)" if modo else "Paradas Informales (Actual)"
    plt.errorbar(grp["prob_parada_informal"], grp["tiempo_media"], yerr=grp["tiempo_std"], fmt="s-", capsize=4, label=etiqueta)
plt.xlabel("Probabilidad de demanda de parada")
plt.ylabel("Tiempo promedio por km (minutos)")
plt.title("Tiempo de Recorrido (1 km) segun Politica de Paradas")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig("grafica_tiempo_cruce.png", dpi=150)
plt.close()