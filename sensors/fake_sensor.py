import random


def read_environment():
    return {
        "temperature": round(random.uniform(22.0, 31.0), 1),
        "humidity": round(random.uniform(40.0, 75.0), 1),
        "brightness": round(random.uniform(50.0, 700.0), 1),
        "noise_level": round(random.uniform(0.1, 1.0), 2),
    }