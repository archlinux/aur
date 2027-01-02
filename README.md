# aur-network-gpd

Arch Linux package of [network-gpd](https://github.com/goabonga/network-gpd):
terminal monitor of the TCP and UDP connections of the machine, made of a
daemon that traces them with eBPF and of its client, built on ctui.

It needs [ctui](https://aur.archlinux.org/packages/ctui) >= 0.2.0, an AUR
dependency: install it first, plain makepkg cannot fetch it.

## Installation

```sh
makepkg -si
sudo systemctl enable --now network-daemon
sudo usermod -aG network-gpd "$USER"      # then log in again
network
```

The package builds the tagged source of the upstream repository,
`https://github.com/goabonga/network-gpd/archive/refs/tags/v<pkgver>.tar.gz`.
The daemon is a system service that runs as its own user, `network-gpd`,
created by the package; systemd gives it the `CAP_BPF` and `CAP_PERFMON`
capabilities that loading the eBPF program requires, on a kernel with BTF
(`/sys/kernel/btf/vmlinux`). The users of the group `network-gpd` reach it
through the socket `/run/network-gpd/network-daemon.sock`. The package does
not enable anything by itself; removing it stops and disables the service.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/network` | the terminal interface |
| `/usr/bin/network-daemon` | the daemon that traces the connections and serves them |
| `/usr/lib/network-gpd/connections.bpf.o` | the eBPF program the daemon loads |
| `/usr/lib/systemd/system/network-daemon.service` | system service of the daemon |
| `/usr/lib/sysusers.d/network-gpd.conf` | the user and group `network-gpd` |
| `/usr/share/man/man1/network.1` | the manual page of the interface |
| `/usr/share/man/man8/network-daemon.8` | the manual page of the daemon |
| `/usr/share/doc/network-gpd/README.md` | the upstream readme |
| `/usr/share/doc/network-gpd/config.toml` | every setting of `~/.config/network-gpd/config.toml` with its default |
| `/usr/share/licenses/network-gpd/LICENSE` | the MIT license |

## Locating the remote addresses

Optional. The daemon locates the remote addresses when its `--geoip` option
names a database of cities in the MaxMind DB format (`.mmdb`), such as
GeoLite2 City or DB-IP City Lite. Neither upstream nor this package ships
one, and no package of the official repositories does: `geoip-database`
holds the legacy `.dat` format, which the daemon cannot read. Get a `.mmdb`
file from its publisher, store it where the service can read it (not under
`/home`, which the unit hides), then add the option to the service:

```sh
sudo systemctl edit network-daemon
```

```ini
[Service]
ExecStart=
ExecStart=/usr/bin/network-daemon --socket /run/network-gpd/network-daemon.sock --bpf /usr/lib/network-gpd/connections.bpf.o --geoip /path/to/cities.mmdb
```

```sh
sudo systemctl restart network-daemon
```

## Update to a new release

Publish the upstream release first. Set `pkgver` (and `pkgrel=1`) to the new
tag `v<pkgver>`, then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

Commit the result as `build: update network-gpd to <pkgver>`.

## Verification

```sh
scripts/check-sums.sh
makepkg --force       # downloads the tagged source, builds it and runs the upstream tests
```

## Publication

The publish workflow sends the package files to the AUR after a successful CI
run on main, or when manually dispatched. It needs the `AUR_SSH_PRIVATE_KEY`
secret: an AUR key allowed to maintain the `network-gpd` package.
