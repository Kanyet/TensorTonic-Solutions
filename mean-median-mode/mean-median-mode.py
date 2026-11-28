from collections import Counter
import numpy as np

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x_arr = np.array(x)
    mean = np.mean(x)
    median = np.median(x)
    counts = Counter(x)
    mode = counts.most_common(1)[0][0]

    return {
        "mean": mean,
        "median": median,
        "mode": mode
    }