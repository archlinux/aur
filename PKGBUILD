pkgbase=zestlogin
pkgname=('zestlogin' 'zestsecrets')
pkgver=0.1.0
_tag=v0.1.0
pkgrel=1
arch=('x86_64')
url="https://github.com/lemonxah/zestlogin"
license=('MIT')
options=('!lto' '!debug')
makedepends=(
  'cargo'
  'libinput'
  'libxkbcommon'
  'mesa'
  'pam'
  'seatd'
  'systemd-libs'
  'wayland'
)
source=("$pkgbase-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('49a801408c63a06858f7ebfabd8a1399773f8b2d66175e1ad8ad73c371ff71df')

prepare() {
  cd "$pkgbase-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgbase-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --workspace --frozen --release
}

package_zestlogin() {
  pkgdesc="Login service with a graphical login screen"
  depends=(
    'gcc-libs'
    'glibc'
    'libglvnd'
    'libinput'
    'libxkbcommon'
    'mesa'
    'pam'
    'pambase'
    'polkit'
    'seatd'
    'systemd'
    'systemd-libs'
    'vulkan-icd-loader'
    'wayland'
    'xkeyboard-config'
  )
  optdepends=(
    'accountsservice: pictures of users'
    'bubblewrap: GIFs and videos as background, together with ffmpeg'
    'ffmpeg: GIFs and videos as background, together with bubblewrap'
    'gnome-keyring: keyring that is unlocked by logging in'
    'kwallet-pam: unlock KWallet by logging in'
    'ttf-fira-sans: light and medium weights of the default font'
    'zestsecrets: keyring that is unlocked by logging in'
    'zestterm: terminal session without a desktop'
  )
  cd "$pkgbase-${_tag#v}"
  ZESTLOGIN_PAM=arch pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_zestsecrets() {
  pkgdesc="Keyring that is unlocked by logging in"
  depends=(
    'dbus'
    'gcc-libs'
    'glibc'
    'pam'
    'pinentry'
    'systemd'
  )
  optdepends=('zestlogin: unlock by logging in')
  cd "$pkgbase-${_tag#v}"
  ZESTSECRETS_MODULES=lib/security pkg/stage-zestsecrets.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
