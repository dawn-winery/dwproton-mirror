"""automate selecting protonfixes based on game exe"""

import os
import sys

# exe basename -> UMU_ID of the protonfixes entry to use
# hoyo games that rely on UMU_USE_STEAM=1 can re-use its other entries
EXE_IDS = {
    "GenshinImpact.exe": "umu-genshin",
    "ZenlessZoneZero.exe": "umu-zenlesszonezero",
    "BH3.exe": "umu-zenlesszonezero",
    "PetitPlanet.exe": "umu-zenlesszonezero",
    "nikke_launcher.exe": "umu-nikke",
    "Endfield.exe": "umu-endfield",
}

LAUNCHER_IDS = {
    ("launcher.exe", "HoYoPlay"): "umu-zenlesszonezero",
    ("Launcher.exe", "GRYPHLINK"): "umu-endfield",
}

# When UMU_ID is unset (running through Steam):
# - don't force protonfixes using UMU_USE_STEAM when the user is running on Steam
# - don't apply the NIKKE protonfix on Steam, stripping SteamGameId there breaks the launcher
STEAM_SENSITIVE_IDS = {"umu-genshin", "umu-zenlesszonezero", "umu-nikke"}


def _log(msg: str) -> None:
    sys.stderr.write(f"dwfixes: {msg}\n")
    sys.stderr.flush()


def _disabled(env) -> bool:
    return any(env.get(v, "0") not in ("", "0") for v in ("PROTONFIXES_DISABLE", "DWFIXES_DISABLE"))


def match(exe_path: str) -> str | None:
    exe = os.path.basename(exe_path)
    parts = exe_path.split(os.sep)

    for (name, component), umu_id in LAUNCHER_IDS.items():
        if exe == name and component in parts:
            return umu_id

    return EXE_IDS.get(exe)


def apply(env=None, argv=None) -> None:
    env = os.environ if env is None else env
    argv = sys.argv if argv is None else argv

    # same conditions protonfixes itself requires before doing anything
    if len(argv) < 3 or "waitforexitandrun" not in argv[1] or _disabled(env):
        return

    umu_id = match(argv[2])
    if not umu_id:
        return

    current_id = env.get("UMU_ID")
    exe = os.path.basename(argv[2])
    if current_id == umu_id:
        _log(f"{exe} matched {umu_id}, already set")
        return
    if current_id is None and umu_id in STEAM_SENSITIVE_IDS:
        _log(f"{exe} matched {umu_id}, skipped on Steam")
        return

    _log(f"{exe} matched, UMU_ID {current_id or '(unset)'} -> {umu_id}")
    env["UMU_ID"] = umu_id
