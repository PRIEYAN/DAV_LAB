# DAV Lab – Program 1
# Source: CS4503 Data Analytics and Visualization Lab Manual
# Installation and Exploration

import importlib
packages=['numpy','scipy','jupyter','statsmodels','pandas','matplotlib','seaborn','plotly','bokeh']
for name in packages:
    try:
        mod=importlib.import_module(name)
        print(f"{name}: {getattr(mod, '__version__', 'installed')}")
    except Exception as e:
        print(f"{name}: ERROR - {e}")
