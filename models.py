from dataclasses import dataclass
import numpy as np

@dataclass
class PressureTap:
    loc: np.ndarray
    norm: np.ndarray
    Cp: float
    
    id: float
