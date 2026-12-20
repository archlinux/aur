# Maintainer: jirian <me@jiriantonu.cz>

pkgname=atc
pkgver=0.3.0
pkgrel=1
pkgdesc='Agents with Tracked Capabilities: a safety-first coding agent built on Scala 3 capture checking'
arch=('any')
url='https://github.com/lampepfl/atc'
license=('Apache-2.0')
depends=('java-runtime>=21' 'bash' 'coreutils' 'findutils' 'grep' 'sed')
makedepends=('java-environment>=21')
install=atc.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$pkgver.tar.gz"
        'atc.sh'
        'atc-rebuild-startup-cache'
        'atc-startup-cache.hook')
sha256sums=('8b36deb4a1ba4c8ced2e533e795d72c523f0078a7a21acde16a95d472ea8970f'
            '4a2ae8bb9313aff2e7bd467b1aeab3ad6335b898da233eb91d3cfec61d860fdb'
            '296e5034d6901a07abc78253ef2cb0378ffd95a5953f4caa036fe8a3617b69f2'
            '9dec93fcaf7e3f30a7fa20794888133366aa11a3b4aefa248949f848bdc8753e')

build() {
  cd "$pkgname-$pkgver"
  # Keep the Mill launcher, Coursier and JVM caches inside $srcdir instead of $HOME.
  export XDG_CACHE_HOME="$srcdir/cache"
  export COURSIER_CACHE="$srcdir/cache/coursier"
  JAVA_TOOL_OPTIONS="-Duser.home=$srcdir/home" ./mill --no-daemon dist
}

package() {
  cd "$pkgname-$pkgver"
  local cache="$pkgdir/usr/share/$pkgname"

  install -Dm644 out/dist.dest/atc.jar "$cache/atc.jar"
  install -Dm644 out/dist.dest/atc-lib.jar "$cache/atc-lib.jar"
  printf 'arch|v%s\n' "$pkgver" > "$cache/release.txt"
  # Disables setup/update/self-update/dev in the wrapper: pacman owns these files.
  printf 'pacman\n' > "$cache/distro.txt"

  install -Dm755 atc "$pkgdir/usr/lib/$pkgname/atc"
  install -Dm755 "$srcdir/atc.sh" "$pkgdir/usr/bin/atc"
  install -Dm755 "$srcdir/atc-rebuild-startup-cache" "$pkgdir/usr/lib/$pkgname/rebuild-startup-cache"
  install -Dm644 "$srcdir/atc-startup-cache.hook" "$pkgdir/usr/share/libalpm/hooks/atc-startup-cache.hook"

  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
