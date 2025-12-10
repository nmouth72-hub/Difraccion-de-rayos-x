import numpy as np
import matplotlib.pyplot as plt

print("=== SIMULADOR XR REALISTA • CON INTENSIDADES ===")
print("1. NaCl")
print("2. Grafito")
print("3. Cobre (Cu)")

material = int(input("Elige material (1-3): "))

# -------------------------------------
# 1) BASE DE DATOS: planos + intensidades reales
# -------------------------------------
if material == 1:
    nombre_material = "NaCl"
    d_planos = [2.82, 1.99, 1.63, 1.41, 1.24, 1.11]
    intensidades = [100, 45, 30, 22, 12, 8]

elif material == 2:
    nombre_material = "Grafito"
    d_planos = [3.35, 2.13, 1.93, 1.67, 1.42, 1.25]
    intensidades = [100, 55, 40, 28, 20, 12]

elif material == 3:
    nombre_material = "Cobre (Cu)"
    d_planos = [2.09, 1.81, 1.49, 1.28, 1.09, 0.91]
    intensidades = [100, 70, 40, 25, 15, 10]

else:
    print("Opción no válida, usando NaCl.")
    nombre_material = "NaCl"
    d_planos = [2.82, 1.99, 1.63, 1.41, 1.24, 1.11]
    intensidades = [100, 45, 30, 22, 12, 8]

# -------------------------------------
# 2) PARÁMETROS DEL SIMULADOR
# -------------------------------------
λ = float(input("Longitud de onda λ (Å, ej: 1.54): "))
max_2theta = float(input("Ángulo máximo 2θ (ej: 80): "))
ancho = float(input("Ancho del pico (0.1–0.3 recomendado): "))

# Ley de Bragg
def bragg_2theta(d, λ):
    s = λ / (2*d)
    if s > 1: return None
    return np.degrees(2*np.arcsin(s))

# Guardar picos reales
picos = []
picos_int = []

for d, I in zip(d_planos, intensidades):
    ang = bragg_2theta(d, λ)
    if ang and ang <= max_2theta:
        picos.append(ang)
        picos_int.append(I / 100)  # normalizamos

# -------------------------------------
# 3) SIMULACIÓN REALISTA
# -------------------------------------
t = np.linspace(0, max_2theta, 4000)
I = np.zeros_like(t)

# Fondo físico + ruido suave
fondo = 0.35*np.exp(-t/80) + 0.05*np.sin(0.25*t)
ruido = np.convolve(0.03*np.random.normal(0,1,len(t)), np.ones(20)/20, "same")

I += fondo + ruido

# Función tipo Voigt
def voigt(x, x0, sigma, gamma):
    return np.real(np.exp(-(x-x0)**2/(2*sigma**2)) / (1 + ((x-x0)/gamma)**2))

# Añadimos picos con intensidad real
for ang, inten in zip(picos, picos_int):
    I += inten * voigt(t, ang, ancho, ancho/2) * 2

# Normalizamos
I -= I.min()
I /= I.max()

# -------------------------------------
# 4) GRÁFICA FINAL
# -------------------------------------
plt.figure(figsize=(10,5))
plt.plot(t, I, linewidth=1.5)
plt.title(f"Simulación XR Realista — {nombre_material}")
plt.xlabel("2θ (grados)")
plt.ylabel("Intensidad (u.a.)")
plt.grid(True)

plt.show()
