# Changelog

## 0.5.0-beta
- Native touch capture on ELAN70A1 / associated HID 04F3:3125.
- Restrict advertised device IDs to the tested hardware.
- 20 driver enrollment stages, match threshold 100, OpenCV 5 build.
- Correct SIGFM point comparator and include its regression test.
- Include prior memory lifetime, deserialization, equality and capture race fixes.
- Keep thermal protection enabled.
- Initial side-by-side Arch Linux packaging; activation is opt-in.

This beta is based on the provided, already-patched source snapshot. It is not
an official libfprint release or a formal security validation.

- Arch package installation, native KDE screen unlock and optional Plasma Login Manager PAM workaround tested on the S435EA.
- No automatic PAM changes.
