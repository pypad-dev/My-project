# %% [pypad-start] v1 sha=016e6a05826f1cde

# %% [config] {"title":"My project"}

# %% [markdown] {"id":"intro"}
"""
# My project

The notebook uses `helpers.py` and `data/scores.csv`, which are files of the project.
"""

# %% [code] {"id":"imports"}
from helpers import average

rows = [line.split(",") for line in open("data/scores.csv").read().splitlines()[1:]]
print(average([int(score) for _, score in rows]))

# %% [output] {"for":"imports","hash":"a8888a10","count":2}
"""
[{"kind":"stream","name":"stdout","text":"hello\n9.0\n"}]
"""

# %% [code] {"id":"8daz42kj"}


# %% [code] {"id":"qgkc9e5v"}


# %% [code] {"id":"a734njqk"}


# %% [code] {"id":"xufptql2"}


# %% [pypad-end]
