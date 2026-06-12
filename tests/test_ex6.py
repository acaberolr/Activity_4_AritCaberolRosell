import pandas as pd
from src import config
from src.exercises import ex6


def test_ex6():
    """Test per a la funció fun_total_goals de l'exercici 6."""
    data = ex6.fun_total_goals(data=pd.read_csv(config.FILE))
    assert data == (18040, 13053, 31093)
