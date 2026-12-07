# gamescope-polaris (AUR)

gamescope built from Arch's `extra/gamescope` recipe plus the patch set
[Polaris](https://github.com/papi-ux/polaris) carries for its Gamescope Stream
mode. It provides and conflicts with `gamescope`, so `pacman -Syu` never swaps
it back to the stock build.

Stock gamescope keeps the pointer out of its PipeWire capture. Polaris asks for
it with `--pipewire-composite-cursor` only when `gamescope --help` lists that
option, so on a stock build the stream has no cursor (Polaris logs
`composite cursor off (... does not list --pipewire-composite-cursor ...)`).
With this package it logs `composite cursor on`.

## Patches

Applied in the order of Polaris's `nix/packages/gamescope-polaris/default.nix`.
Sources: `nix/patches/gamescope/` in the Polaris repository.

| Patch | What it does | State |
|---|---|---|
| `10-pipewire-offer-10-bit-BT2020-PQ.patch` | Offers 10-bit BT.2020/PQ formats on the PipeWire node, so HDR reaches the stream | `steamcompmgr.cpp` hunk ported to 3.17.1 |
| `11-pipewire-composite-cursor.patch` | `--pipewire-composite-cursor`: paints the pointer into the capture (off by default) | ported to 3.17.1 |
| `12-polaris-stamp-version-polhdrN.patch` | Adds `+polhdr2` to `gamescope --version` | as in Polaris |
| `02-headless-hdr-colorimetry.patch` | Headless backend: real SDR unless HDR is on | as in Polaris |
| `03-pipewire-prefer-dmabuf.patch` | PipeWire buffers advertise DmaBuf, MemFd and MemPtr | as in Polaris |
| `06-prefer-discrete-gpu-2217.patch` | Headless prefers the discrete GPU (ValveSoftware/gamescope#2217) | as in Polaris |

The options are off unless asked for, so other gamescope uses behave as stock.

## Check

```sh
gamescope --version 2>&1 | grep polhdr2
gamescope --help 2>&1 | grep pipewire-composite-cursor
journalctl --user -u polaris -b | grep 'composite cursor'
```

## Updating to a new gamescope

1. Set `pkgver` to the new tag and `pkgrel=1`.
2. Run `makepkg -o` and check that every patch applies. A failed hunk needs
   porting; Polaris's copies follow gamescope master, not releases.
3. Run `updpkgsums`, then `makepkg --printsrcinfo > .SRCINFO`.
4. Build with `makepkg -f`, install it, and check the commands above.
