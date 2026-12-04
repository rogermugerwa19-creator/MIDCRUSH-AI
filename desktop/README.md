# MIDCRUSH AI Desktop

MIDCRUSH AI Desktop is the desktop-assistant edition of MIDCRUSH AI. It is adapted from [MARK LVII by FatihMakes](https://github.com/FatihMakes/Mark-LVII).

The original desktop application source is kept under this `desktop/` folder so it does not replace or interfere with the existing MIDCRUSH AI website at the repository root.

## Windows 11 installation

1. Install **64-bit Python 3.12** from [python.org](https://www.python.org/downloads/windows/). Python 3.11 and 3.13 are also supported by the upstream setup.
2. Open this `desktop` folder in File Explorer.
3. Right-click `install_windows.ps1` and choose **Run with PowerShell**, or run `powershell -NoProfile -ExecutionPolicy Bypass -File .\install_windows.ps1` from PowerShell.
4. When setup finishes, double-click `run_windows.bat`.
5. On first launch, enter your Gemini API key in the setup panel, or choose the local-model option and configure a compatible local provider in Settings.

The first setup installs Python packages and the Chromium/Firefox browser runtimes used by browser automation. Keep the computer connected to the Internet while setup runs.

## Screen-control improvements

This fork includes fixes for multi-monitor desktop use:

- Screen capture selects the display containing the active application instead of always capturing the primary display.
- The virtual desktop bounds include secondary screens and negative monitor origins.
- Vision coordinates are translated from monitor-local image pixels to absolute desktop coordinates using the monitor origin and measured image scale.
- Screen geometry regression tests cover secondary displays, negative origins, and HiDPI scaling.

Run the platform-independent screen geometry tests from this folder:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
```

These tests validate coordinate calculations. They do not replace a real interaction test on the target Windows laptop. Windows accessibility and input permissions depend on the apps and security policy on that machine.

## Wake word

The inherited optional wake-word feature still recognises **“Hey Jarvis”**. Changing the assistant's displayed name does not retrain the wake-word model.

## Attribution and licence

The desktop code is adapted from **MARK LVII**, Copyright © 2026 FatihMakes. The upstream project is licensed under **Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0)**. The original licence is preserved in [LICENSE](LICENSE), and the upstream source is linked above.

Changes in this fork include MIDCRUSH AI branding, a Windows setup launcher, documentation, multi-monitor capture and screen-coordinate fixes, and regression tests. The upstream code and adaptations may only be used under the licence's non-commercial terms. Commercial use requires separate written permission from the rights holder.

MIDCRUSH AI is an independent adaptation and is not affiliated with or endorsed by FatihMakes.
