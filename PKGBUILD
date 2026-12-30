pkgbase=zestlogin
pkgname=('zestlogin' 'zestsecrets')
pkgver=0.1.3
_tag=v0.1.3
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
sha256sums=('3c506eb1d8a8ed41f2c82ab9f777215b92ec0ec32a0dccabfd57674f617ee702')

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
  pkgdesc="Login manager with a graphical login screen and a lock screen"
  provides=('display-manager')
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
    'espeak-ng: speech on the login and lock screen'
    'ffmpeg: GIFs and videos as background, together with bubblewrap'
    'fprintd: log in and unlock with a fingerprint'
    'gnome-keyring: keyring that is unlocked by logging in'
    'kwallet-pam: unlock KWallet by logging in'
    'ttf-fira-sans: light and medium weights of the default font'
    'xorg-server: X11 sessions'
    'xorg-xrdb: ~/.Xresources in X11 sessions'
    'zestsecrets: keyring that is unlocked by logging in'
    'zestterm: terminal session without a desktop'
  )
  cd "$pkgbase-${_tag#v}"
  ZESTLOGIN_PAM=arch pkg/stage.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_zestsecrets() {
  pkgdesc="Keyring (Secret Service) that is unlocked by logging in"
  provides=('org.freedesktop.secrets')
  depends=(
    'dbus'
    'gcc-libs'
    'glibc'
    'pam'
    'pinentry'
    'systemd'
  )
  optdepends=(
    'polkit: unlock when logging in without a password'
    'xdg-desktop-portal: secrets for Flatpak programs'
    'zestlogin: unlock by logging in'
  )
  cd "$pkgbase-${_tag#v}"
  ZESTSECRETS_MODULES=lib/security pkg/stage-zestsecrets.sh "$pkgdir/usr" target/release
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
