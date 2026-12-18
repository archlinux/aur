# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Based on https://aur.archlinux.org/packages/caddy-cloudflare

pkgname=caddy-cloudflare-l4
_pkgver_caddy=2.11.9
_pkgver_cloudflare=0.2.4
_pkgver_l4=0.1.3
pkgver="$_pkgver_caddy.$_pkgver_cloudflare.$_pkgver_l4"
pkgrel=1
pkgdesc="Caddy web server with plugins (Cloudflare DNS, L4)"
arch=('x86_64')
url="https://github.com/caddyserver/caddy"
license=('Apache-2.0')
depends=('glibc')
makedepends=('go' 'xcaddy')
provides=("caddy")
conflicts=("caddy")
source=('Caddyfile'
        'caddy.service'
        'caddy.sysusers'
        'caddy.tmpfiles'
        'Caddyfile-example')
sha256sums=('9bca9b879484cd1e6c7191c83e077ba9c851c2c10c998333219179bfb0fb93f7'
            '85b50d8d8cbb4854f100712519398a7a860c592e75983086ad167ad7d34cb75d'
            'a9294eeba17a8fd57cf11cef21e2eb3719a016646eeac0764a0d9f9f380a40ef'
            'c3119c98b285c4bf10c0581fba09b87df3999e0e5a335d94f074eae454a99e70'
            '5e7ebbe2b5b85bb6ecd8849910869b30f8b072c387279678992e84e9c23474b0')
backup=("etc/caddy/Caddyfile")

build() {
  export CGO_CPPFLAGS="$CPPFLAGS"
  export CGO_CFLAGS="$CFLAGS"
  export CGO_CXXFLAGS="$CXXFLAGS"
  export CGO_LDFLAGS="$LDFLAGS"
  # xcaddy disables cgo by default, which external (hardened) linking needs
  export CGO_ENABLED=1
  # also passed to "go get", which rejects -mod=readonly
  export XCADDY_GO_BUILD_FLAGS="-buildmode=pie -trimpath -modcacherw -ldflags=-linkmode=external"
  xcaddy build v${_pkgver_caddy} \
    --with github.com/caddy-dns/cloudflare@v$_pkgver_cloudflare \
    --with github.com/mholt/caddy-l4@v$_pkgver_l4
}

package() {
  # Install the executables
  install -d "$pkgdir"/usr/bin/
  install -m 755 caddy "$pkgdir"/usr/bin/

  # Basic configuration with example
  install -Dm 644 "${srcdir}/Caddyfile" "${pkgdir}/etc/caddy/Caddyfile"
  install -d "${pkgdir}/etc/caddy/conf.d"
  install -Dm 644 "${srcdir}/Caddyfile-example" -t "${pkgdir}/etc/caddy/conf.d"

  # Systemd service setup
  install -Dm 644 "${srcdir}/caddy.service" -t "${pkgdir}/usr/lib/systemd/system"
  install -Dm 644 "${srcdir}/caddy.sysusers" "${pkgdir}/usr/lib/sysusers.d/caddy.conf"
  install -Dm 644 "${srcdir}/caddy.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/caddy.conf"
}
