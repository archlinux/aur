# Maintainer: Ludovic Lerus <little.corn3620@fastmail.com>
pkgname=hubble.md-bin
pkgver=0.4.1
pkgrel=2
pkgdesc="Local-first Markdown editor (Hubble desktop app) — prebuilt binary"
arch=('x86_64' 'aarch64')
url="https://hubble.md"
license=('MIT')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils'
         'at-spi2-core' 'util-linux-libs' 'libsecret' 'bash')
optdepends=('libappindicator-gtk3: system tray icon support'
            'org.freedesktop.secrets: keyring for Chat sign-in (gnome-keyring, keepassxc or kwallet)')
provides=("hubble.md=$pkgver" "hubble-md=$pkgver")
conflicts=('hubble.md' 'hubble-md')
options=('!strip' '!debug')
source_x86_64=("hubble.md-$pkgver-x86_64.deb::https://github.com/bholmesdev/hubble.md/releases/download/desktop-v$pkgver/hubble_${pkgver}_amd64.deb")
source_aarch64=("hubble.md-$pkgver-aarch64.deb::https://github.com/bholmesdev/hubble.md/releases/download/desktop-v$pkgver/hubble_${pkgver}_arm64.deb")
# MIT license isn't inside the .deb; pull it from the tagged source.
source=("hubble.md-$pkgver-LICENSE::https://raw.githubusercontent.com/bholmesdev/hubble.md/desktop-v$pkgver/LICENSE")
sha256sums=('86ee45fc09f4b8b03eb68e2ba5fbb3eca0ace3e5ece46f805d8c6103266230b4')
sha256sums_x86_64=('de2a93a7c42214e172cd630977bdbb4190da7deb16d615f497c8cfced5018f49')
sha256sums_aarch64=('02bb2e73d3ac26c4735b9b4ddb27141501e9dc30cc31840cfae1e32e7aabfd76')

package() {
	cd "$srcdir"

	# Extract the .deb's data payload into $pkgdir (ar -> data.tar.xz -> pkgdir).
	bsdtar -xOf hubble.md-$pkgver-*.deb data.tar.xz | bsdtar -xpf - -C "$pkgdir"

	# Launcher instead of a bare symlink to /opt/Hubble/hubble.md: see
	# MAINTAINER.md (keyring). Point the desktop entry at it too.
	install -Dm755 /dev/stdin "$pkgdir/usr/bin/hubble.md" <<'EOF'
#!/bin/bash
# Hubble launcher. See MAINTAINER.md in the packaging repo.

# Extra Electron/Chromium flags, one per line, # starts a comment line.
flags=()
flags_file="${XDG_CONFIG_HOME:-$HOME/.config}/hubble.md-flags.conf"
if [[ -r $flags_file ]]; then
	while IFS= read -r line || [[ -n $line ]]; do
		line="${line#"${line%%[![:space:]]*}"}"
		line="${line%"${line##*[![:space:]]}"}"
		[[ -z $line || $line == \#* ]] && continue
		flags+=("$line")
	done < "$flags_file"
fi

# Chat sign-in needs Electron's safeStorage backed by a real keyring. Chromium
# picks one only on desktops it recognizes (GNOME, KDE, Xfce, ...) and falls
# back to plaintext elsewhere (Hyprland, Sway, niri, ...), which Hubble refuses.
# There, default to the freedesktop Secret Service (gnome-keyring, KWallet's
# ksecretd, KeePassXC) unless the user picked a --password-store.
store=--password-store=gnome-libsecret
[[ ${XDG_CURRENT_DESKTOP:-} == *KDE* ]] && store=
for arg in "${flags[@]}" "$@"; do
	[[ $arg == --password-store* ]] && store=
done
exec /opt/Hubble/hubble.md "${flags[@]}" ${store:+"$store"} "$@"
EOF
	sed -i 's|^Exec=/opt/Hubble/hubble.md|Exec=hubble.md|' \
		"$pkgdir/usr/share/applications/hubble.md.desktop"
	grep -q '^Exec=hubble.md ' "$pkgdir/usr/share/applications/hubble.md.desktop"

	# Arch has unprivileged user namespaces; ship chrome-sandbox non-SUID.
	chmod 0755 "$pkgdir/opt/Hubble/chrome-sandbox"

	install -Dm644 "hubble.md-$pkgver-LICENSE" \
		"$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
