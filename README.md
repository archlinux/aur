# obs-midi-cuehand (AUR)

Arch Linux packaging for [obs-midi-cuehand](https://git.deadhexagon.com/deadhexagon/obs-midi-cuehand), an OBS Studio plugin that turns a MIDI control surface into a mixing desk and cue board. Faders and knobs drive source volume and balance; buttons, pads and transport keys switch scenes, toggle mutes, filters and source visibility, start and stop streams and recordings, or fire any OBS hotkey action. It reads MIDI through the ALSA sequencer, so class-compliant USB controllers work without setup, and it follows hotplug.

This repository holds only the `PKGBUILD` and its `.SRCINFO`. The plugin's source, documentation and issue tracker live upstream.

## Installing

With an AUR helper:

```sh
paru -S obs-midi-cuehand
```

Or by hand:

```sh
git clone https://aur.archlinux.org/obs-midi-cuehand.git
cd obs-midi-cuehand
makepkg -si
```

Restart OBS afterwards. To confirm the plugin loaded, open Help, Log Files, View Current Log and look for `[obs-midi-cuehand] loaded`.

## What the package installs

| Path | Contents |
| --- | --- |
| `/usr/lib/obs-modules/plugins/obs-midi-cuehand.so` | the plugin |
| `/usr/share/licenses/obs-midi-cuehand/LICENSE` | upstream's GPL-2.0-or-later text |

The plugin goes in `obs-modules/plugins`, the third-party directory OBS 33 introduced. Older OBS releases search `/usr/lib/obs-plugins` instead and would never see it, which is why the package depends on `obs-studio>=33`. If you run an OBS 32 or older built from somewhere other than the Arch repositories, this package is the wrong tool; build upstream with `make install-plugin`, which picks the legacy directory on its own.

## Flatpak OBS

This package does nothing for the Flathub build of OBS (`com.obsproject.Studio`). The Flatpak loads plugins against its own bundled Qt, which trails Arch's, so a plugin linked on the host fails with ``version `Qt_6.x' not found``. Use upstream's `make flatpak` target, which compiles inside the Flatpak's SDK and installs to the per-user Flatpak plugin directory.

## Using it

Open Tools, MIDI Cuehand. The top half of the dialog lists every MIDI port the plugin has subscribed to and echoes the last message received; the bottom half is the mapping table. Click Add, then Learn, wiggle the control, and pick an action and target. Mappings save immediately to `~/.config/obs-studio/plugin_config/obs-midi-cuehand/mappings.json`.

The full list of actions, value matching and inversion rules is in the upstream README.

## Troubleshooting

If the plugin never appears in the Tools menu, check `obs --version`. Anything below 33 is looking in the wrong directory (see above).

If a controller is missing from the device list, check that the sequencer sees it with `aconnect -l` (from `alsa-utils`). The OBS log records each port as it connects and the reason for any port it failed to subscribe to.

## Packaging notes

The source is pinned to an upstream commit (`_commit`) with a checksum over the checkout, which needs pacman 6.1 or newer. `pkgver()` reads the `version=` line of upstream's `VERSION` file, so the package version always matches what the plugin reports about itself. Upstream's `release=` line is their Debian revision and has no bearing on `pkgrel`.

To update to a new upstream release:

```sh
# set _commit to the new tag's commit and pkgver to the new version, reset pkgrel=1
updpkgsums
makepkg -f
namcap PKGBUILD obs-midi-cuehand-*.pkg.tar.zst
makepkg --printsrcinfo > .SRCINFO
```

Build with `PLUGINDIR` passed explicitly, as the `PKGBUILD` does. Upstream's Makefile otherwise guesses the directory from `pkg-config --modversion libobs` on the build machine, which is correct on a current Arch system but not something a package should rely on.

## License

The packaging files in this repository are 0BSD, the AUR's default for package sources, declared in [REUSE.toml](REUSE.toml) with the text in [LICENSES/0BSD.txt](LICENSES/0BSD.txt). The plugin itself is GPL-2.0-or-later, as declared in the `PKGBUILD`'s `license` array, and its license text is installed to `/usr/share/licenses/obs-midi-cuehand/`.
