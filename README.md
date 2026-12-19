# Weapon FOV for Borderlands: The Pre-Sequel

A simple slider for how big your first-person gun looks on screen in Borderlands: The Pre-Sequel.

## What it does

**Gun Size (%)**: 50 to 130, default 100.

- Lower = your gun and arms look smaller and further away (like raising a weapon FOV).
- Higher = bigger and closer.
- 100 = the game's normal size.

Your normal FOV doesn't change. When you aim down sights the game's own value fades back in, so your sights still line up.

The setting is saved and comes back every time you start the game.

## Requirements

- Borderlands: The Pre-Sequel on PC
- The Python SDK mod manager: [willow2-mod-manager](https://github.com/bl-sdk/willow2-mod-manager/releases/latest)

## Installation

### 1. Install the mod manager (skip this if you already have it)

1. Install the Microsoft Visual C++ Redistributable: [vc_redist.x86.exe](https://aka.ms/vs/17/release/vc_redist.x86.exe).
2. Download `willow2-sdk.zip` from the [willow2-mod-manager releases page](https://github.com/bl-sdk/willow2-mod-manager/releases/latest). Don't download the "Source code" files.
3. Open your game folder. In Steam: right-click the game, then **Manage → Browse local files**. The default is `C:\Program Files (x86)\Steam\steamapps\common\BorderlandsPreSequel`.
4. Extract everything in the zip straight into the game folder so the folders merge. If it asks to overwrite files, say yes.
5. Start the game. You should see a new **MODS** option on the main menu.

The official guide with pictures and a video is on the [SDK mod database](https://bl-sdk.github.io/).

### 2. Install Weapon FOV

1. Download **`weapon_fov.sdkmod`** from the [latest release](../../releases/latest).
2. Put it in the **`sdk_mods`** folder inside your game folder. Don't unzip it.
3. Start the game, open **MODS**, select **Weapon FOV** and enable it.
4. Open its options and move the slider until your gun looks the way you like.

## Uninstall

Disable it in the MODS menu, or delete `weapon_fov.sdkmod` from the `sdk_mods` folder.

## Notes

- Only changes your own screen, so it's fine in co-op.
- Don't use it together with another mod that also changes weapon or viewmodel FOV. They would fight over the same setting.
- Found a problem? [Open an issue](../../issues).
