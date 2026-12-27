# Maintainer: prietus <https://github.com/prietus>
#
# Builds Orion from the latest commit on main:
#
#   cd contrib/arch && makepkg -si

pkgname=orion-mail-git
pkgver=0.1.0.r12.g9bbcc74
pkgrel=1
pkgdesc="A fast terminal mail client: IMAP, POP3, JMAP and mbox, native HTML and images, OpenPGP with YubiKey"
arch=('x86_64' 'aarch64')
url="https://github.com/prietus/orion-mail"
license=('MIT OR Apache-2.0')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'git')
optdepends=(
  'gnupg: OpenPGP (sign, encrypt, decrypt; YubiKey through scdaemon)'
  'chromium: the original view (V): HTML drawn by a browser engine'
  'poppler: PDF attachments shown as text inside Orion'
  'libsecret: passwords and OAuth tokens in the system keyring (secret-tool)'
  'xdg-utils: open links and attachments (xdg-open)'
  'firefox: verification codes at the field that asks for them (the extension in contrib/browser)'
)
# Cargo does its own (thin) LTO; makepkg's LTO flags break some -sys crates.
options=('!lto')
source=("$pkgname::git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$pkgname"
  # No release tags yet: the Cargo version, the commit count and the commit.
  local version
  version=$(sed -n '/^\[workspace.package\]/,/^\[/s/^version = "\(.*\)"/\1/p' Cargo.toml)
  printf '%s.r%s.g%s' "$version" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc --print host-tuple)"
}

build() {
  cd "$pkgname"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release -p orion-tui
}

package() {
  cd "$pkgname"
  install -Dm755 target/release/orion-mail "$pkgdir/usr/bin/orion-mail"
  # The user service, pointing at the packaged binary.
  install -Dm644 contrib/orion-mail.service "$pkgdir/usr/lib/systemd/user/orion-mail.service"
  sed -i 's|^ExecStart=.*|ExecStart=/usr/bin/orion-mail daemon|' "$pkgdir/usr/lib/systemd/user/orion-mail.service"
  # Lets Firefox start orion-mail for the extension that offers verification codes.
  install -Dm644 contrib/browser/orion_mail.json -t "$pkgdir/usr/lib/mozilla/native-messaging-hosts/"
  install -Dm644 contrib/browser/extension/* -t "$pkgdir/usr/share/doc/$pkgname/examples/browser-extension/"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -Dm644 contrib/waybar.jsonc -t "$pkgdir/usr/share/doc/$pkgname/examples/"
}
