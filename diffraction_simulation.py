import numpy as np

def calculate_light_intensity(amplitude, phase):
    """
    Calculates the light intensity from amplitude and phase.
    Intensity is proportional to the square of the amplitude.
    """
    return amplitude**2

if __name__ == "__main__":
    # Example usage
    amplitude = np.array([[1.0, 0.8], [0.7, 1.2]])
    phase = np.array([[0.0, np.pi/4], [np.pi/2, 3*np.pi/4]])
    intensity = calculate_light_intensity(amplitude, phase)
    print("Light Intensity:")
    print(intensity)
