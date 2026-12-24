# ============================================================
# DeepTrack/__init__.py  (deprecated alias for ocetrac.DepthTrack)
# ============================================================
"""
Deprecated: `ocetrac.DeepTrack` has been renamed to `ocetrac.DepthTrack`.

Importing this module (or any of its submodules, such as
`ocetrac.DeepTrack.grid`) emits a `DeprecationWarning` and gives you the
matching `ocetrac.DepthTrack` objects. Import from `ocetrac.DepthTrack`
instead.
"""
from __future__ import annotations

import sys
import warnings

from .. import DepthTrack as _DepthTrack
from ..DepthTrack import grid, tracker, utils
from ..DepthTrack import *  # noqa: F401,F403
from ..DepthTrack import __all__  # noqa: F401

warnings.warn(
    "ocetrac.DeepTrack has been renamed to ocetrac.DepthTrack. "
    "Import from ocetrac.DepthTrack instead.",
    DeprecationWarning,
    stacklevel=2,
)

# Make `import ocetrac.DeepTrack.grid` (etc.) resolve to the DepthTrack
# submodules instead of failing.
for _name in ("grid", "tracker", "utils"):
    sys.modules[f"{__name__}.{_name}"] = getattr(_DepthTrack, _name)


def __getattr__(name: str):
    # Forward anything else, including private helpers such as
    # _wrap_longitude, to ocetrac.DepthTrack.
    return getattr(_DepthTrack, name)
