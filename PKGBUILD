# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgbase=kiri-bin
pkgname=('kiri-bin' 'kiri-lite-bin' 'kiri-ui-bin')
pkgver=0.3.4
pkgrel=1
pkgdesc="Tiny, fast container runtime speaking the Docker API"
arch=('x86_64' 'aarch64')
url="https://runkiri.com"
_gh="https://github.com/libracoder/kiri"
license=('Apache-2.0')
options=('!strip' '!debug')
source=('kiri.sysusers' 'kiri-path.sh' 'kiri.install')
source_x86_64=(
  "kiri-${pkgver}-x86_64.rpm::${_gh}/releases/download/v${pkgver}/kiri-${pkgver}-1.x86_64.rpm"
  "kiri-lite-${pkgver}-x86_64.deb::${_gh}/releases/download/v${pkgver}/kiri-lite_${pkgver}_amd64.deb"
  "kiri-ui-${pkgver}-x86_64.rpm::${_gh}/releases/download/v${pkgver}/kiri-ui-${pkgver}-1.x86_64.rpm"
)
source_aarch64=(
  "kiri-${pkgver}-aarch64.rpm::${_gh}/releases/download/v${pkgver}/kiri-${pkgver}-1.aarch64.rpm"
  "kiri-lite-${pkgver}-aarch64.deb::${_gh}/releases/download/v${pkgver}/kiri-lite_${pkgver}_arm64.deb"
)
noextract=("kiri-${pkgver}-"{x86_64,aarch64}.rpm "kiri-lite-${pkgver}-"{x86_64,aarch64}.deb "kiri-ui-${pkgver}-x86_64.rpm")
sha256sums=('b51af0fe564133bb9c44003954b7179ef29f30a4118712485a54c0db5e43512d'
            '644847bf7123f538aab0e2dad11b491f18905c6237a4e46048d816e2b74d4df9'
            'cc85676414f87b4c07af61e8df1a298fd3cc82fed4ec7024dec250fc629ced47')
sha256sums_x86_64=('5da9f452883772fc8075da7e41d0bb2bbaddf3c0b8e4b354b6b12139d053e029'
                   'f0fa753df65a348c59eee21121c4ca5844a915e56b1891a2a877fe8efb84bcbb'
                   'c2b82f5f7b5ac7c9fccb727c263a7489bfddf689bcd57cd944613826493897ec')
sha256sums_aarch64=('77fea52ef9bf1a90df5253b8d357a58c350df4a7b3b56e06149d859cd1de2021'
                    '393b6937d94b24174d7f5ac939d8bab893ab12d447663e2ba6e88647f9c5e51d')

_fixup() {
  install -Dm644 "$srcdir/kiri.sysusers" "$pkgdir/usr/lib/sysusers.d/kiri.conf"

  find "$pkgdir" -type d -exec chmod 755 {} +
}

_unpack_deb() {
  local _deb=$1 _tmp
  _tmp=$(mktemp -d "$srcdir/deb.XXXXXX")
  bsdtar -xf "$_deb" -C "$_tmp"
  bsdtar -xpf "$_tmp"/data.tar.* -C "$pkgdir"
  rm -rf "$_tmp"

  install -dm755 "$pkgdir/usr/lib/systemd/system"
  mv "$pkgdir/lib/systemd/system/kiri.service" "$pkgdir/usr/lib/systemd/system/"
  rm -rf "$pkgdir/lib"

  _fixup
}

_unpack_rpm() {
  bsdtar -xpf "$1" -C "$pkgdir"

  rm -rf "$pkgdir/usr/lib/.build-id"

  _fixup
}

package_kiri-bin() {
  pkgdesc+=" (bundled docker CLI, Compose, buildx)"
  depends=('glibc' 'polkit')
  optdepends=(
    'docker: system docker CLI (preferred over the bundled one when installed)'
    'docker-compose: system Compose plugin (preferred over the bundled one)'
    'docker-buildx: system buildx plugin (preferred over the bundled one)'
  )
  provides=('kiri')
  conflicts=('kiri-lite-bin' 'kiri-git')
  install=kiri.install

  _unpack_rpm "kiri-${pkgver}-${CARCH}.rpm"

  mv "$pkgdir/usr/share/licenses/kiri" "$pkgdir/usr/share/licenses/$pkgname"

  install -dm755 "$pkgdir/usr/lib/kiri"
  mv "$pkgdir/usr/libexec/kiri/bin" "$pkgdir/usr/lib/kiri/bin"
  mv "$pkgdir/usr/libexec/kiri/docker" "$pkgdir/usr/lib/kiri/docker"
  sed -i 's|/usr/libexec/kiri/bin/docker|/usr/lib/kiri/bin/docker|' "$pkgdir/usr/lib/kiri/docker"

  install -dm755 "$pkgdir/usr/libexec/docker"
  mv "$pkgdir/usr/libexec/kiri/cli-plugins" "$pkgdir/usr/libexec/docker/cli-plugins"
  rmdir "$pkgdir/usr/libexec/kiri"

  install -dm755 "$pkgdir/usr/lib/kiri/path"
  ln -s /usr/lib/kiri/docker "$pkgdir/usr/lib/kiri/path/docker"
  install -Dm644 "$srcdir/kiri-path.sh" "$pkgdir/etc/profile.d/kiri.sh"
}

package_kiri-lite-bin() {
  pkgdesc+=" (engine only)"
  depends=('glibc')
  optdepends=(
    'docker: docker CLI to talk to the engine'
    'polkit: pkexec for kiri host-access'
  )
  provides=('kiri')
  conflicts=('kiri-bin' 'kiri-git')
  install=kiri.install

  _unpack_deb "kiri-lite-${pkgver}-${CARCH}.deb"

  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  ln -s /usr/share/doc/kiri-lite/LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  ln -s /usr/share/doc/kiri-lite/NOTICE "$pkgdir/usr/share/licenses/$pkgname/NOTICE"
}

package_kiri-ui-bin() {
  pkgdesc="Desktop app for the Kiri container runtime"
  arch=('x86_64')
  provides=('kiri-ui')
  conflicts=('kiri-ui')
  depends=('kiri' 'libgcc' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'webkit2gtk-4.1')

  bsdtar -xpf "kiri-ui-${pkgver}-${CARCH}.rpm" -C "$pkgdir"
  rm -rf "$pkgdir/usr/lib/.build-id"
  mv "$pkgdir/usr/share/licenses/kiri-ui" "$pkgdir/usr/share/licenses/$pkgname"
  find "$pkgdir" -type d -exec chmod 755 {} +
}
