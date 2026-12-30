# aur-iwd-dnsmasq

Arch Linux package of iwd-dnsmasq, which forwards the DHCP DNS and search
domain received by iwd to dnsmasq through openresolv, packaged for the AUR.

## Installation

```sh
makepkg -si
sudo systemctl restart iwd
```

The package has no upstream repository: its two scripts are local sources
of the recipe, checked by their sha256. It depends on `iwd`, `dnsmasq` and
`openresolv`. iwd registers its DNS servers and its search domain in
openresolv under separate keys, so the dnsmasq subscriber of openresolv
cannot pair them; the subscriber of this package does it and writes one
`server=/<domain>/<server>` rule per pair in `/etc/dnsmasq.d/iwd.conf`,
then restarts dnsmasq if it runs.

On install and upgrade, the install script adds
`conf-dir=/etc/dnsmasq.d/,*.conf` to `/etc/dnsmasq.conf` unless a `conf-dir`
for that directory is already there, then runs `iwd-dnsmasq-setup`. It sets
`NameResolvingService=resolvconf` in the `[Network]` section of
`/etc/iwd/main.conf` and adds `name_servers=127.0.0.1` to
`/etc/resolvconf.conf` unless `name_servers` is already set there. It is
idempotent. iwd must be restarted once to use openresolv.

## What it installs

| File | Purpose |
| --- | --- |
| `/usr/bin/iwd-dnsmasq-setup` | points iwd to openresolv and openresolv to dnsmasq |
| `/usr/lib/resolvconf/iwd-dnsmasq` | the openresolv subscriber that writes `/etc/dnsmasq.d/iwd.conf` |
| `/etc/dnsmasq.d/` | the directory dnsmasq reads the rules from |

## Update to a new release

Set `pkgver` (and `pkgrel=1`), then:

```sh
updpkgsums
makepkg --printsrcinfo > .SRCINFO
```

## Verification

```sh
scripts/check-sums.sh
makepkg --force
```
