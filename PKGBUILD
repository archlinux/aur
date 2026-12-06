# Maintainer: Matthias Puchstein <matthias at puchstein dot lu>

pkgname=owlbar-bin
_pkgname=owlbar
pkgver=0.1.0
pkgrel=1
pkgdesc='Wayland bar, popouts and on-screen display for mango and niri, drawn in the Apex holo language (prebuilt)'
arch=(x86_64)
url='https://somegit.dev/Owlibou/owlbar'
license=(GPL-3.0-or-later MIT Apache-2.0 LGPL-2.1-or-later)
# What the binary links (readelf -d: NEEDED): glibc (libc, libm, ld.so),
# gcc-libs (libgcc_s) and libxkbcommon.
depends=(gcc-libs glibc libxkbcommon)
optdepends=('otf-geist-mono-nerd: the Nerd Font every glyph comes from'
            'noto-fonts: text fallback'
            'ttf-nerd-fonts-symbols-mono: glyphs when the main font has none'
            'mangowm: workspaces, active window and pile through mmsg'
            'niri: workspaces and active window through niri msg'
            'owlnc: the notifications module and toast keep-outs'
            'pipewire-pulse: volume and mic OSD, audio controls (pactl)'
            'wireplumber: audio controls (wpctl)'
            'stasis: the idle plan in the System popout'
            'notmuch: the mail module'
            'khal: the agenda module'
            'todoman: the tasks module (todo)'
            'curl: the weather module (wttr.in) and remote cover art'
            'bluez: the bluetooth module'
            'upower: the battery module'
            'power-profiles-daemon: power profiles in the battery module'
            'gamemode: the gamemode module'
            'tailscale: the tailscale module')
provides=("$_pkgname")
conflicts=("$_pkgname")
# The release binary carries no debug info, so a -debug package would be empty.
options=(!debug)
# The source of truth for owlbar-bin on the AUR: owlbar's release workflow
# copies this file into the AUR clone on each tag, then sets pkgver, pkgrel
# and b2sums. Edit it here, never on the AUR.
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-x86_64-linux.tar.gz")
b2sums=('2e6ed0e389c9a217670387f657dcbe14f21071ae0ec24367069176bd304dd6041a0242082d2f2e3205f4a2d6cf0f20b197c4d7f7a2533c196704bddb8ac300d1')

package() {
  cd "$_pkgname-$pkgver-x86_64-linux"
  install -Dm755 owlbar "$pkgdir/usr/bin/owlbar"
  # A user unit: `systemctl --user enable --now owlbar`.
  install -Dm644 owlbar.service "$pkgdir/usr/lib/systemd/user/owlbar.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 Apex-MIT.txt "$pkgdir/usr/share/licenses/$pkgname/Apex-MIT.txt"
  install -Dm644 THIRD-PARTY-NOTICES.txt "$pkgdir/usr/share/licenses/$pkgname/THIRD-PARTY-NOTICES.txt"
  # owlkit's built-in themes, compiled in (THEMES.md says which is which).
  for f in Apache-2.0-TokyoNight.txt LGPL-2.1-or-later-Adwaita.txt THEMES.md; do
    install -Dm644 "$f" "$pkgdir/usr/share/licenses/$pkgname/$f"
  done
  install -Dm644 README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
  install -Dm644 DESIGN.md "$pkgdir/usr/share/doc/$_pkgname/DESIGN.md"
}
