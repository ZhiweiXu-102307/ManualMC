import numpy as np

def strain2stress(strain_0, strain_90, strain_45, E_modulus, G_modulus):
    strain_x = strain_0
    strain_y = strain_90
    strain_xy = 2*strain_45 - strain_0 - strain_90

    stress_x = E_modulus * strain_x * 10**-6
    stress_y = E_modulus * strain_y * 10**-6
    stress_xy = G_modulus * strain_xy * 10**-6

    return stress_x, stress_y, stress_xy

def stress2circle(stress_x, stress_y, stress_xy):
    x_center = (stress_x + stress_y) / 2
    radius = np.sqrt((stress_x - stress_y)**2 / 4 + stress_xy**2)

    return x_center, radius
    
if __name__ == "__main__":
    pass
    