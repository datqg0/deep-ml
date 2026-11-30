import numpy as np

def calculate_contrast(img) -> int:
    """
    Calculate the contrast of a grayscale image.
    Args:
        img (numpy.ndarray): 2D array representing a grayscale image with pixel values between 0 and 255.
    """
    # Your code here
    mini = 255
    maxi = 0
    for i in img:
        for p in i:
            mini = min(mini,p)
            maxi = max(maxi,p)
    return maxi-mini