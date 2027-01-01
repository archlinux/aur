# Maintainer: kkernick <kkernick at protonmail dot com>
pkgname=antimony-sandbox
pkgdesc="Sandbox Applications"
pkgver=7.0.0
pkgrel=1

install=antimony.install
license=("Unlicense")
url="https://github.com/kkernick/antimony"
source=("git+$url#tag=$pkgver")
b2sums=("SKIP")
depends=(glibc bubblewrap libseccomp xdg-dbus-proxy dbus)
makedepends=(git cargo pkgconf zstd)
arch=("any")

prepare() {
  cd $srcdir/antimony
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd $srcdir/antimony
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release --workspace
}

check() {
  cd $srcdir/antimony
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR=target
  cargo test
}

package() {
  cd $srcdir/antimony
  install -Dm755 "target/release/antimony" "$pkgdir/usr/bin/antimony"

  for binary in antimony-monitor antimony-spawn antimony-dumper antimony-open antimony-tracer antimony-notify antimony-writer antimony-reaper antimony-lockdown antimony-ping; do
    install -Dm755 "target/release/$binary" "$pkgdir/usr/share/antimony/utilities/$binary"
  done

  for profile in $(ls config/profiles); do
	  install -Dm644 "config/profiles/$profile" "$pkgdir/usr/share/antimony/config/profiles/$profile"
  done

  for feature in $(ls config/features); do
	  install -Dm644 "config/features/$feature" "$pkgdir/usr/share/antimony/config/features/$feature"
  done

  install -Dm644 "config/default.toml" "$pkgdir/usr/share/antimony/config/profiles/default.toml"
  install -Dm644 "config/profile.toml" "$pkgdir/usr/share/antimony/config/profile.toml"
  install -Dm644 "config/feature.toml" "$pkgdir/usr/share/antimony/config/feature.toml"

  install -Dm644 "config/config.toml" "$pkgdir/etc/antimony.toml"

  # AppArmor profile
  install -Dm644 "install/antimony" "$pkgdir/etc/apparmor.d/antimony"

  # Pacman hook to refresh caches on system updates
  install -Dm644 "hooks/pm/pacman.hook" "$pkgdir/usr/share/libalpm/hooks/antimony-refresh.hook"
  install -Dm755 "hooks/pm/refresh" "$pkgdir/usr/share/antimony/hooks/refresh"

  # Build the shell completions
  target/release/antimony_generator
  install -Dm644 "generated/antimony.bash" "$pkgdir/usr/share/bash-completion/antimony"
  install -Dm644 "generated/antimony.fish" "$pkgdir/usr/share/fish/vendor_completions.d/antimony.fish"
  install -Dm644 "generated/_antimony" "$pkgdir/usr/share/zsh/site-functions/_antimony"

  # Install services
  install -Dm644 "install/antimony-ping.service" "$pkgdir/usr/lib/systemd/user/antimony-ping.service"
  install -Dm644 "install/antimony-refresh-daily.timer" "$pkgdir/usr/lib/systemd/system/antimony-refresh-daily.timer"
  install -Dm644 "install/antimony-refresh-weekly.timer" "$pkgdir/usr/lib/systemd/system/antimony-refresh-weekly.timer"
  install -Dm644 "install/antimony-refresh-daily.service" "$pkgdir/usr/lib/systemd/system/antimony-refresh-daily.service"
  install -Dm644 "install/antimony-refresh-weekly.service" "$pkgdir/usr/lib/systemd/system/antimony-refresh-weekly.service"
}
