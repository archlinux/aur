# nlbwmon on Arch Linux

A makepkg recipe and native systemd deployment for upstream nlbwmon. No UCI,
procd, firewall rules or OpenWrt-specific libnl-tiny are required. The package
uses full libnl, and libubox must already be installed (e.g. from the AUR).

## Build and install

Review PKGBUILD, then as an ordinary user:

```sh
sudo pacman -S --needed base-devel git cmake libnl zlib
pacman -Q libubox
makepkg -si
```

The recipe removes the upstream forced -Os and -g3 compiler flags.

## Configure and start

Edit `/etc/nlbwmon.conf`. Set `NLBWMON_NETWORKS` to the actual LAN CIDRs; for
example:

```ini
NLBWMON_NETWORKS="-s 192.168.10.0/24 -s fd12:3456:789a::/64"
```

Do not include upstream carrier/router private subnets. Use globally routed
IPv6 LAN prefixes too, if applicable. Config is parsed by systemd, not by Bash.
The unit deliberately refuses to start with an empty network list.

```sh
sudo systemctl daemon-reload
sudo systemctl enable --now nlbwmon.service
systemctl status nlbwmon.service
sudo journalctl -u nlbwmon.service -b
sysctl net.netfilter.nf_conntrack_acct
```

No service is automatically enabled or started by package installation. The
service loads conntrack netlink and applies the accounting sysctl on first
start. At boot, modules-load.d and sysctl.d handle early initialization. A local
sysctl override can disable accounting; the unit then fails its preflight.
Existing flows created before accounting was enabled may not contain counters;
allow them to expire or reconnect normally. No conntrack table flush is needed.

The default event policy on current kernels is automatic; if you deliberately
set nf_conntrack_events=0, restore automatic (2) or enabled (1) events via your
own sysctl configuration. Check kernel logs and daemon logs for dropped netlink
events, and if needed raise net.core.rmem_max to at least the configured -b value
in your local sysctl configuration. This package does not change it globally.

## Query

```sh
sudo nlbw -c show -g mac -o -rx_bytes
sudo nlbw -c json -g mac
sudo nlbw -c json -g ip
sudo nlbw -c list
sudo nlbw -c commit
```

The socket remains at the upstream default `/run/nlbwmon.sock` (/var/run is a
symlink on Arch). The service uses a restrictive umask and root-only persistent
state. Do not expose this control socket to arbitrary users; it also accepts
commands to commit the database. A future Cockpit module can query it using
Cockpit administrative access. Use only on networks you administer, with
appropriate notice to users; no packet payload capture is needed.

## Runtime and persistence

- /usr/bin/nlbwmon and /usr/bin/nlbw (symlink)
- /etc/nlbwmon.conf (pacman backup entry, preserves local edits)
- /usr/lib/systemd/system/nlbwmon.service
- /usr/lib/modules-load.d/nlbwmon.conf
- /usr/lib/sysctl.d/60-nlbwmon.conf
- /usr/share/nlbwmon/protocols
- /var/lib/nlbwmon (created by systemd, persistent archive)

The native period is monthly (first day), not a daily history or a live-rate
archive. The default here polls established flows every ten seconds and commits
memory to persistent storage every five minutes. SIGTERM saves in-memory data;
there may still be uncollected active-flow bytes. A private /tmp isolates the
upstream 0.db scratch file from other processes; it is not guaranteed to survive
service restarts. A crash or power failure may lose recent unsaved data.

nlbwmon reads and resets connection-tracking counters (zero-on-read). Run only
one collector that consumes counters this way. Do not rely on unchanged cumulative
conntrack counters for another tool or firewall accounting rule.
Offloaded/untracked traffic may be missing; local switching and router-local
traffic may not correspond to WAN-only usage. MAC grouping may merge unknown
MAC addresses; use IP grouping or both fields where necessary. NAT, overlapping
LAN/WAN subnets and changing IPv6 prefixes can affect attribution.

## Upgrade and removal

Rebuild with `makepkg -si` when upstream or your patches change. Restart the
service explicitly after upgrading to load the new binary/configuration.
Before removing:

```sh
sudo systemctl disable --now nlbwmon.service
sudo pacman -R nlbwmon-git
```

The data directory is not package-owned and is retained. The sysctl setting in
the running kernel is not automatically reverted; the package does not unload
conntrack or reset accounting at removal. Keep your database and configuration
backups if migrating from a manually installed daemon. Do not start a second
instance concurrently with the packaged service.

Upstream: https://github.com/jow-/nlbwmon
