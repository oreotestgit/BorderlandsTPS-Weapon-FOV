"""
Weapon FOV for Borderlands: The Pre-Sequel: a slider for how big your first-person gun and arms look.

Borderlands: The Pre-Sequel draws your arms and gun in a foreground layer with its own FOV (PlayerController.ForegroundFOV). A wider
foreground FOV makes the gun smaller and further away, a narrower one makes it bigger. Your normal FOV doesn't change.
While you aim down sights the game's own value comes back (blended in and out with the zoom), so sights still line up.
"""

from __future__ import annotations

import math
from typing import Any

import unrealsdk
from mods_base import SliderOption, build_mod, get_pc, hook
from unrealsdk.hooks import Type

__version__ = "1.0.0"

_state: dict[str, Any] = {"base": None, "written": None, "k": 1.0}


def _func(*paths: str) -> str:
    """The first of these functions the game has (BL1 Enhanced and Classic differ)."""
    for p in paths:
        for cand in (p, p.replace(":", ".")):
            try:
                if unrealsdk.find_object("Function", cand) is not None:
                    return p
            except Exception:  # noqa: BLE001, S112
                continue
    return paths[0]


def _fov_for(base: float, k: float) -> float:
    """The foreground FOV that makes things look k times their size at `base`."""
    half = math.radians(base) / 2
    return max(10.0, min(160.0, math.degrees(2 * math.atan(math.tan(half) / max(0.05, k)))))


def _pc() -> Any:
    try:
        return get_pc(possibly_loading=True)
    except TypeError:
        return get_pc()


@hook("WillowGame.WillowPlayerController:PlayerTick", Type.POST)
def _tick(obj: Any, args: Any, ret: Any, func: Any) -> None:
    pc = _pc()
    if pc is None or obj._get_address() != pc._get_address():
        return
    try:
        cur = float(pc.ForegroundFOV)
    except Exception:  # noqa: BLE001
        return
    written = _state["written"]
    if written is None or abs(cur - written) > 0.01:
        _state["base"] = cur  # the game set it itself (weapon swap, zoom, its own settings): the new normal
    base = _state["base"]
    try:
        zoomed = bool(pc.IsZoomed())
    except Exception:  # noqa: BLE001
        zoomed = False
    target = 1.0 if zoomed else float(size_option.value) / 100.0
    k = _state["k"] + (target - _state["k"]) * min(1.0, float(getattr(args, "DeltaTime", 0.016)) * 12.0)
    _state["k"] = k
    if abs(k - 1.0) < 0.002:
        if written is not None:
            pc.ForegroundFOV = base  # back to the game's own value; stop managing it
            _state["written"] = None
        _state["k"] = 1.0
        return
    new = _fov_for(base, k)
    pc.ForegroundFOV = new
    _state["written"] = new


size_option = SliderOption(
    "gun_size",
    100,
    min_value=50,
    max_value=130,
    step=1,
    is_integer=True,
    display_name="Gun Size (%)",
    description="How big your first-person gun and arms look (a weapon / viewmodel FOV slider). Lower = smaller and"
                " further away, 100 = the game's normal size. Aiming down sights isn't changed, so sights still line up.",
)


def _on_disable() -> None:
    pc = _pc()
    if pc is not None and _state["written"] is not None and _state["base"] is not None:
        try:
            pc.ForegroundFOV = _state["base"]
        except Exception:  # noqa: BLE001, S110
            pass
    _state.update(base=None, written=None, k=1.0)


mod = build_mod(options=[size_option], hooks=[_tick], on_disable=_on_disable)
