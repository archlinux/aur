# Maintainers: Jiri Antonu <jirka@nullable.group>, Matouš Kavalík <matous@kavalik.net>

pkgname=flexibee-client
pkgver=2026.8.4
pkgrel=1
# Java major version required by upstream; prepare() fails if the .deb asks for another one
_javaver=11
pkgdesc="ABRA Flexi Economic System"
arch=('any')
url="http://www.flexibee.eu/"
license=('custom')
depends=('xdg-utils' "java-runtime=${_javaver}")
makedepends=('curl')
conflicts=('flexibee' 'flexibee-client-bin')

# Always builds the newest release; upstream redirects this URL to the current .deb.
# pkgver above is only the last known version, the real one is set by pkgver().
_latest_url="https://www.flexibee.eu/download/latest/deb/client"

prepare() {
  # Resolve the latest release and download it (reused on rebuilds of the same version)
  local _url _deb
  _url=$(curl -fsS -o /dev/null -w '%{redirect_url}' "$_latest_url")
  if [ -z "$_url" ]; then
    error "Could not resolve the latest ABRA Flexi release from ${_latest_url}"
    return 1
  fi
  _deb="${SRCDEST:-$startdir}/${_url##*/}"
  if [ ! -f "$_deb" ]; then
    msg2 "Downloading ${_url##*/}..."
    curl -fL --retry 3 -o "$_deb.part" "$_url" && mv "$_deb.part" "$_deb" || return 1
  fi

  # Extract the .deb package
  bsdtar -xf "$_deb" data.tar.* control.tar.*
  tar -xf data.tar.* -C "$srcdir"

  # Catch upstream switching Java versions (e.g. Depends: temurin-11-jre | ...).
  # The upstream launcher locates the matching JVM under /usr/lib/jvm by itself.
  local _upstream_javaver
  _upstream_javaver=$(tar -xOf control.tar.* ./control | sed -n 's/^Depends:.*temurin-\([0-9]\+\)-jre.*/\1/p')
  if [ "$_upstream_javaver" != "$_javaver" ]; then
    error "Upstream requires Java '${_upstream_javaver:-unknown}', but this PKGBUILD depends on Java ${_javaver}."
    error "Update _javaver in the PKGBUILD."
    return 1
  fi
}

pkgver() {
  tar -xOf control.tar.* ./control | sed -n 's/^Version: //p'
}

package() {
  # Ensure target directories exist
  mkdir -p "$pkgdir/usr/bin"
  mkdir -p "$pkgdir/usr/share"

  # Copy upstream files
  cp -a usr/bin/* "$pkgdir/usr/bin/"
  cp -a usr/share/* "$pkgdir/usr/share/"

  # Configuration
  install -Dm644 etc/default/flexibee "$pkgdir/etc/default/flexibee"
}

