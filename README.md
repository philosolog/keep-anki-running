# Keep Anki Running

A small macOS Anki add-on that keeps Anki running when you press Command-W in the main window. This is useful if you use AnkiConnect with another application and want it to stay available.

## Install

1. Download [Keep Anki Running.ankiaddon](https://github.com/philosolog/keep-anki-running/releases/tag/v1.0.0) from the release assets.
2. In Anki, open **Tools → Add-ons → Install from file**.
3. Select the downloaded file and restart Anki.

## Behavior

| Action | Expected behavior |
|---|---|
| ⌘W in Anki's main window | Minimize the window, keeping Anki running |
| ⌘W in secondary windows | Retain Anki's normal behavior |
| ⌘Q or red main-window close button | Quit normally |
| Click the minimized window in the Dock | Restore Anki |

The add-on uses a window-scoped Qt shortcut. It does not alter your decks or collection data.

## Compatibility

Verified on macOS with Anki 26.9.5 (Qt 6): installation, startup, minimization of the main window using Command-W, and an AnkiConnect API response after minimization. The handler also passed preliminary mocked tests for window scope. The add-on also passed automated tests in Anki 26.11 without a visible window: Command-W in the main and secondary windows, profile switching, and quitting while minimized. Secondary-window behavior has not been verified in a live test, and other Anki versions have not been tested.

## Build from source

Run from the repository root:

```sh
python3 -m zipfile -c "Keep Anki Running.ankiaddon" __init__.py manifest.json README.md
```

To revert, disable or remove the add-on in Anki's Add-ons manager and restart Anki.
