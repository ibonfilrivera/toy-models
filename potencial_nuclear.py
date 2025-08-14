import numpy as np

# Números atómicos
Z = np.array([8, 1, 1])

# Coordenadas en Ångström
coords_angstrom = np.array([
    [0.000000,  0.000000,  0.000000],  # O
    [0.000000,  0.757160,  0.586260],  # H
    [0.000000, -0.757160,  0.586260]   # H
])

# Conversión a Bohr
ANGSTROM_TO_BOHR = 1#.8897259886
coords_bohr = coords_angstrom * ANGSTROM_TO_BOHR

# Calcular distancias R_ij
M = len(Z)
E_nuc = 0.0
for A in range(M):
    for B in range(i, N):
        if B>A:
            R_AB = np.linalg.norm(coords_bohr[A] - coords_bohr[B])
            E_nuc += (Z[A] * Z[B]) / R_AB

print(f"Energía de repulsión nuclear: {E_nuc:.6f} Hartree")

