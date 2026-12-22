# SakuTerm — Java Android Studio fork starter

This is a setup kit, not a complete offline Android project or compiled APK. It obtains the real Java-based Termux upstream project on your PC and changes its display name. Internet, Git, Python 3, Android Studio, and the upstream-required JDK/SDK/NDK are needed.

## Setup (Windows PowerShell or Linux)
1. Inspect official releases: https://github.com/termux/termux-app/releases . Choose a release tag or commit you trust.
2. Run `python setup.py --ref YOUR_VERIFIED_TAG` (replace the placeholder). On Windows `py -3` may be used instead of `python`.
3. Open the generated `SakuTerm` directory in Android Studio. Use its existing Gradle wrapper and upstream build instructions; install the SDK/NDK versions requested by Gradle.
4. Build a debug APK using Android Studio or `gradlew.bat assembleDebug` on Windows / `./gradlew assembleDebug` on Linux. Locate output under `app/build/outputs/apk/`. Build success is not assumed.

## Important compatibility decision
This first prototype preserves `com.termux`, native prefix, bootstrap and upstream package configuration. It cannot coexist with official Termux and a different signing key cannot update an installed official APK. Use a clean emulator or separate test device; do not uninstall an existing Termux containing data. A distinct application ID requires rebuilding bootstrap and compatible packages, configuring a signed repository, and auditing native paths and integrations. Do not blindly replace all `com.termux` strings.

## Welcome logo
After installing on a test device, copy the contents of `welcome.sh` into a file in the terminal home directory, then run `bash welcome.sh`. This is an optional shell banner, not an automatic APK integration. To enable it, add `source "$HOME/welcome.sh"` once to the interactive shell startup file after reviewing it.

## Acceptance tests on device
- Fresh bootstrap and interactive PTY, keyboard shortcuts, multiple sessions.
- `pkg update`, `pkg upgrade`, `pkg install python php nodejs git openssh htop btop` (verify package availability individually if needed).
- `python --version`, `python -m pip --version`, `php -v`, `node -v`, `htop`, `btop`.
- `python -m pip install requests` in a test virtual environment.
- Codex: verify official supported platform and installation instructions; test `codex --version`, login and a harmless test project. If native binary fails, investigate supported Linux environment via PRoot; do not claim success without testing.
- AGY: identify exact official distribution and supported architecture before installation; test version and interactive operation.
- Verify Android background process behavior and scoped storage.

Retain upstream copyright notices and licenses. Review branding and distribution obligations before publishing. No upstream source or APK is bundled in this kit because network access was unavailable during creation. No Android build or device test has been performed.
