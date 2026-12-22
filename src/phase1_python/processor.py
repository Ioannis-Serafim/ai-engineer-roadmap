import pandas as pd
import os

skript_ordner = os.path.dirname(os.path.abspath(__file__))
path = os.path.join(skript_ordner, '..', '..', 'data')

df = pd.read_json(os.path.join(path), '')