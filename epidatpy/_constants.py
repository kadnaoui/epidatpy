from importlib.metadata import version
from typing import Final

__version__: Final = version("epidatpy")
HTTP_HEADERS: Final = {"User-Agent": f"epidatpy/{__version__}"}
BASE_URL: Final = "https://api.delphi.cmu.edu/epidata/"
CAST_BASE_URL: Final = "https://delphi.cmu.edu/epidata/v5/"

# Longest URL, in bytes, sent to the cast-API: its server answers 414 once a GET URL passes about
# 8192 bytes, and its endpoints do not take a POST, so `df()` splits a longer request by signal.
CAST_MAX_URL_LENGTH: Final = 8000
