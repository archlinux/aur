# uuplugin-netns

Runs the [UU accelerator](https://aur.archlinux.org/packages/uuplugin-bin) and
the games you choose in their own network namespace on Arch Linux.

UU installs policy routing rules that take priority over a Clash/mihomo TUN, so
accelerating a game normally cuts off everything else that relies on the proxy.
With this package, UU's rules, iptables entries, DNS redirection and TUN stay in
a namespace with its own LAN address, and the host's routing is left alone.

This is an unofficial add-on. It contains no UU binaries.

## Requirements

- `uuplugin-bin`, or a package that provides it
- A wired network interface (macvlan does not work over Wi-Fi)
- A DHCP server, and a network that allows a second MAC address on your port

## Installation

```bash
paru -S uuplugin-netns
```

## Usage

Quit Steam if it is already running, then:

```bash
uu-run steam
```

This starts UU if it is not running yet. It asks for your password through
`sudo`, so run it from a terminal.

In the UU mobile app, on the same LAN, select the device with the namespace's
address and start accelerating. To see that address:

```bash
sudo ip -n uu -4 -br addr show uu0
```

Only programs started with `uu-run`, and their children, are accelerated.

When the last `uu-run` exits, UU and the namespace are stopped, even if you
started UU by hand. They are left running if `uuplugin` is enabled at boot, or
if a program started with `uu-run` is still running in the background.

To keep UU running all the time, enable `uuplugin`; it brings up the namespace
itself:

```bash
sudo systemctl enable --now uuplugin
```

To stop everything by hand, quit Steam first, then:

```bash
sudo systemctl stop uuplugin uuplugin-netns
```

## Uninstallation

Quit Steam and anything else started with `uu-run`, then:

```bash
sudo systemctl disable uuplugin
sudo pacman -R uuplugin-netns
```

Removing the package stops UU and deletes the namespace, but does not disable
`uuplugin`. If you keep UU installed and leave it enabled, it will start in the
host's network at the next boot, without any isolation.

## Configuration

`/etc/uuplugin-netns.conf`:

| Key | Meaning |
|---|---|
| `INTERFACE` | Wired interface to attach to. Empty: use the wired default route. |
| `NAMESERVERS` | DNS servers used inside the namespace. |

The namespace's MAC address is derived from `/etc/machine-id`, so it is stable
and can be given a fixed DHCP lease.

## Limitations

- Programs in the namespace do not use the host's proxy and cannot connect to
  the host itself, which is a macvlan restriction.
- Stopping `uuplugin-netns` disconnects everything still running in the
  namespace. Restart those programs with `uu-run`.

## Publishing

Every push to `main` builds the package in an Arch container and publishes it to
the AUR. The workflow needs an `AUR_SSH_PRIVATE_KEY` repository secret. After
changing a packaged file, bump `pkgver` or `pkgrel`, then run:

```bash
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```
