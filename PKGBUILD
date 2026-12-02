# Maintainer: codingncaffeine <codingncaffeine@users.noreply.github.com>
# AUR binary package for Mailbox — repackages the official GitHub release tarball.
# Submit by pushing this (plus the generated .SRCINFO) to ssh://aur@aur.archlinux.org/mailbox-bin.git
#   makepkg --printsrcinfo > .SRCINFO
pkgname=mailbox-bin
pkgver=0.7.3
pkgrel=1
pkgdesc="Desktop mail client with a ribbon, calendar peek and reading pane (POP3, IMAP, SMTP)"
arch=('x86_64' 'aarch64')
url="https://github.com/codingncaffeine/Mailbox"
license=('GPL-3.0-or-later')
provides=('mailbox')
conflicts=('mailbox')
# Chromium renders the reading pane and ships inside the tarball; nss to alsa-lib are the system
# libraries it links against. libsecret keeps passwords in the keyring through secret-tool;
# libnotify raises the toasts. The publish is otherwise self-contained (.NET bundled).
depends=('glibc' 'gcc-libs' 'bash'
         'fontconfig' 'libx11' 'libxext' 'libxi' 'libxrandr' 'libxcursor' 'libice' 'libsm'
         'libglvnd' 'wayland' 'libxkbcommon' 'mesa' 'glib2'
         'nss' 'nspr' 'at-spi2-core' 'libcups' 'dbus' 'expat' 'pango' 'cairo' 'systemd-libs'
         'libxcb' 'libxcomposite' 'libxdamage' 'libxfixes' 'alsa-lib'
         'libsecret' 'libnotify')
optdepends=('libldap: look people up in a company or university LDAP directory'
            'hunspell-en_us: spelling, against the desktop dictionaries'
            'ttf-carlito: renders mail set in Calibri at the same metrics'
            'ttf-caladea: renders mail set in Cambria at the same metrics'
            'gtk3: file dialogs where no desktop portal answers'
            'xdg-desktop-portal: file dialogs through the desktop'
            'xorg-xwayland: the send/receive progress window on Wayland, shown without taking the keyboard')
options=('!strip')   # self-contained .NET bundle — stripping breaks it
# One tarball per machine, each a self-contained publish for that architecture. The .NET names
# differ from Arch's — linux-x64 and linux-arm64 against x86_64 and aarch64 — so the release
# asset's name is not the array's suffix and the two cannot be folded into one line.
source_x86_64=("$url/releases/download/v$pkgver/Mailbox-$pkgver-linux-x64.tar.gz")
source_aarch64=("$url/releases/download/v$pkgver/Mailbox-$pkgver-linux-arm64.tar.gz")
sha256sums_x86_64=('bcbbd760cee922db5a5cbc3154aa6e29c21d8548fd4b7d0b3b95415f930c30cd')
# Filled from the release's own aarch64 tarball, the same step as the line above it. Until an
# aarch64 asset is published there is nothing to hash, and a hash that is merely plausible is
# worse than one makepkg refuses.
sha256sums_aarch64=('SKIP')
# Unpacked in package() into a folder of its own rather than by makepkg into srcdir: makepkg
# keeps srcdir between builds, so an upgrade built where the last version was built found the
# previous version's files and tarball link there and shipped them.
noextract=("Mailbox-$pkgver-linux-x64.tar.gz" "Mailbox-$pkgver-linux-arm64.tar.gz")

package() {
    local stage="$srcdir/stage"
    rm -rf "$stage"
    mkdir -p "$stage"
    case "$CARCH" in
        x86_64) bsdtar -xf "$srcdir/Mailbox-$pkgver-linux-x64.tar.gz" -C "$stage" ;;
        aarch64) bsdtar -xf "$srcdir/Mailbox-$pkgver-linux-arm64.tar.gz" -C "$stage" ;;
    esac

    install -dm755 "$pkgdir/usr/lib/mailbox" "$pkgdir/usr/bin" "$pkgdir/usr/share/doc/mailbox"
    cp -a "$stage"/. "$pkgdir/usr/lib/mailbox/"

    # The tarball carries the desktop files and licenses for a reader who unpacks it by hand;
    # here they go where a package puts them.
    DESTDIR="$pkgdir" PREFIX=/usr bash "$stage/packaging/install-desktop-files.sh" > /dev/null
    rm -rf "$pkgdir/usr/lib/mailbox/packaging" "$pkgdir/usr/lib/mailbox/assets"
    for f in LICENSE NOTICES.txt Selawik-LICENSE.txt; do
        install -Dm644 "$stage/$f" "$pkgdir/usr/share/doc/mailbox/$f"
        rm -f "$pkgdir/usr/lib/mailbox/$f"
    done
    install -Dm644 "$stage/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # The launcher confines the application in a hardened transient systemd user unit; it
    # execs the binary directly where there is no user manager to ask.
    sed 's|@LIB@|/usr/lib/mailbox|' "$stage/packaging/mailbox-launcher.sh" \
        > "$pkgdir/usr/bin/mailbox"
    chmod 755 "$pkgdir/usr/bin/mailbox"
}
