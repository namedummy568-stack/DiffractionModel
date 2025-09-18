import numpy as np

def calculate_light_intensity(amplitude, phase):
    """
    Calculates the light intensity from amplitude and phase.
    Intensity is proportional to the square of the amplitude.
    """
    return amplitude**2

def calculate_fourier_transform_diffraction(field_at_aperture, dx, L, wavelength):
    """
    Calculates the far-field diffraction pattern using Fourier Transform.

    Args:
        field_at_aperture (np.ndarray): Complex amplitude of the field at the aperture plane.
        dx (float): Sampling interval in the aperture plane.
        L (float): Distance to the observation plane.
        wavelength (float): Wavelength of light.

    Returns:
        np.ndarray: Complex amplitude of the field in the observation plane.
    """
    # Number of samples
    N = field_at_aperture.shape[0]

    # Frequency coordinates
    df = 1 / (N * dx)
    fx = np.fft.fftfreq(N, d=dx)
    fy = np.fft.fftfreq(N, d=dx)
    FX, FY = np.meshgrid(fx, fy)

    # Fourier Transform of the field at the aperture
    FT_aperture = np.fft.fft2(field_at_aperture)

    # Propagation factor (Fresnel approximation for simplicity)
    k = 2 * np.pi / wavelength
    propagation_factor = np.exp(1j * k * L) * np.exp(-1j * np.pi * wavelength * L * (FX**2 + FY**2))

    # Field in the observation plane
    field_at_observation = FT_aperture * propagation_factor

    return field_at_observation

if __name__ == "__main__":
    # Example usage for calculate_light_intensity
    amplitude = np.array([[1.0, 0.8], [0.7, 1.2]])
    phase = np.array([[0.0, np.pi/4], [np.pi/2, 3*np.pi/4]])
    intensity = calculate_light_intensity(amplitude, phase)
    print("Light Intensity:")
    print(intensity)

    # Example usage for calculate_fourier_transform_diffraction
    # Create a simple aperture (e.g., a square aperture)
    aperture_size = 1e-3  # 1 mm
    num_samples = 128
    x = np.linspace(-aperture_size / 2, aperture_size / 2, num_samples)
    y = np.linspace(-aperture_size / 2, aperture_size / 2, num_samples)
    X, Y = np.meshgrid(x, y)

    # Define a simple square aperture
    aperture = np.zeros((num_samples, num_samples), dtype=complex)
    aperture[(np.abs(X) < aperture_size/4) & (np.abs(Y) < aperture_size/4)] = 1.0

    dx = x[1] - x[0]
    L = 1.0  # 1 meter propagation distance
    wavelength = 500e-9  # 500 nm

    diffracted_field = calculate_fourier_transform_diffraction(aperture, dx, L, wavelength)
    diffracted_intensity = np.abs(diffracted_field)**2

    print("\nDiffracted Intensity (center 5x5 pixels):")
    center = num_samples // 2
    print(diffracted_intensity[center-2:center+3, center-2:center+3])
