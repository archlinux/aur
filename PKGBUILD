# Maintainer: SkyfaR
#
# Baut "Stargate SG-1 The Alliance: Redial" (Mod für UT2004) lokal aus den Original-Downloads.
# Das Paket enthält Spieldateien, die aus DEINEN Downloads erzeugt wurden: nur für dich,
# niemals ein fertiges Paket hochladen oder weitergeben (Hinweis des Redial-Projekts).
# Die Liste der Downloads samt Prüfsummen steht in sources.json (gemeinsam mit Windows);
# tools/sources.py check prüft, dass dieses PKGBUILD dazu passt.
# Unsere Skripte kommen als Archiv von gatewanderers.de (gebaut mit tools/release.py; es enthält
# kein PKGBUILD, daher hängt seine Prüfsumme nicht von dieser Datei ab). Updates: pacman/AUR-Helfer;
# der Starter meldet eine neue Version nur (signierte Liste, höchstens einmal am Tag, abschaltbar).

pkgname=stargate-redial
pkgver=0.2.0
pkgrel=1
_patchtag=3374-rc3
_patchzip=OldUnreal-UT2004Patch3374-Windows-d906d39a.zip
_sga=Stargate_SG-1_-_The_Alliance-2005-12-15.7z
_ffmpeg=ffmpeg-2025-01-08-git-251de1791e-essentials_build
_ffmpegtag=2025-01-08-git-251de1791e
_sevenzr=26.06
_scripts=$pkgname-$pkgver-$pkgrel
# Einstellungen des Baus (auch per Umgebung, z. B. STARGATE_REDIAL_NO_BAKED_GRASS=1 makepkg -si):
# Sprache, in der das Spiel startet (de|en|fr; umstellen später mit stargate-redial --sprache),
# Tastenbelegung (leer: qwertz bei de, sonst qwerty), vorgebackenes Gras in Mission 2 (wie bei
# Redial an; 1 = abwählen spart 2,4 GB Platte und bis zu 1,4 GB Speicher)
_language=${STARGATE_REDIAL_LANGUAGE:-de}
_keyboard=${STARGATE_REDIAL_KEYBOARD:-}
_nobakedgrass=${STARGATE_REDIAL_NO_BAKED_GRASS:-0}
pkgdesc="Stargate SG-1 The Alliance: Redial (UT2004-Mod), lokal aus den Original-Downloads gebaut, läuft mit Proton/Wine"
arch=('x86_64')
url="https://gatewanderers.de/redial/"
license=('MIT' 'LicenseRef-proprietary')
depends=('bash' 'python' 'umu-launcher')
optdepends=(
  'wine: zweiter Weg zum Starten (stargate-redial --wine), wine-cachyos stellt es auch bereit'
  'gamemode: Leistungsprofil während des Spielens'
  'mangohud: Leistungsanzeige (stargate-redial --mangohud)'
  'zenity: Abfrage der Nutzungsbedingungen beim ersten Start aus dem Menü, Fortschritt der HD-Texturen'
  'kdialog: Abfrage der Nutzungsbedingungen beim ersten Start aus dem Menü, Fortschritt der HD-Texturen (KDE)'
  'libnotify: Hinweise beim Start aus dem Menü (auch: neue Version verfügbar)'
)
makedepends=('wine' 'unshield' '7zip' 'libarchive' 'openssl' 'xorg-server-xvfb')
options=('!strip' '!debug' '!lto' 'emptydirs')
install=$pkgname.install
# ~8,5 GB Spieldaten: Komprimieren kostet viel Zeit und bringt wenig
PKGEXT='.pkg.tar'
source=(
  "UT2004.iso::https://files.oldunreal.net/UT2004.ISO"
  "https://github.com/OldUnreal/UT2004Patches/releases/download/$_patchtag/$_patchzip"
  "https://github.com/Stargate-Redial/alliance-redial/releases/download/v$pkgver/Stargate-Redial-Alliance-v$pkgver-win64.zip"
  # Ed25519-Signatur des Redial-Projekts; umbenannt, weil makepkg *.sig für GPG hält
  "Stargate-Redial-Alliance-v$pkgver-win64.zip.ed25519::https://github.com/Stargate-Redial/alliance-redial/releases/download/v$pkgver/Stargate-Redial-Alliance-v$pkgver-win64.zip.sig"
  "https://archive.org/download/StargateSG1TheAlliance20051215/$_sga"
  "https://github.com/GyanD/codexffmpeg/releases/download/$_ffmpegtag/$_ffmpeg.7z"
  "7zr-$_sevenzr.exe::https://github.com/ip7z/7zip/releases/download/$_sevenzr/7zr.exe"
  "https://gatewanderers.de/downloads/stargate-redial/$_scripts.tar"
)
noextract=(
  "UT2004.iso"
  "$_patchzip"
  "Stargate-Redial-Alliance-v$pkgver-win64.zip"
  "$_sga"
  "$_ffmpeg.7z"
)
sha256sums=('43e9182ae20bcbc0f6f4588fee6c1b336c261f1465403118a1973b09b1a22541'
            '16bd65fcf736163e1f00fbb9404a492489bea6869d87496dcd15c2fed4d96dd2'
            '881cf6ab20745a3ea8812c09d1fa8f1ffe4a842ab92658e42e93d6e26a0e3161'
            '6cdcd500eff854b3a8dc348cd524cd22e668a46a95f8fde5c734d54c989d3549'
            'd70e15d5ceb479bb8443f2c0bcf2d8884f913a02033d7d8a8e33f80e622d47f4'
            '500ddf7957c8a132ab577b37e98256f5d1baa129c562da880de025c1fbca1633'
            'e80db2dad715a6c5adabe292d31ed54e11f4e9b99ca349827b50573b175891bc'
            '75a08f29ae4d4b6d40e7ce21ebb14a9a347e521511f6843acff8a5e61d540fea')

prepare() {
  bash "$srcdir/$_scripts/stargate-redial-build" verify-sig \
    --zip "$srcdir/Stargate-Redial-Alliance-v$pkgver-win64.zip" \
    --sig "$srcdir/Stargate-Redial-Alliance-v$pkgver-win64.zip.ed25519"
}

build() {
  local jobs extra=()
  jobs=$(sed -n 's/.*-j *\([0-9][0-9]*\).*/\1/p' <<<"${MAKEFLAGS:-}")
  [ -z "$jobs" ] || extra+=(--jobs "$jobs")
  [ -z "$_keyboard" ] || extra+=(--keyboard "$_keyboard")
  [ "$_nobakedgrass" != 1 ] || extra+=(--no-baked-grass)
  rm -rf "$srcdir/game" "$srcdir/work"
  bash "$srcdir/$_scripts/stargate-redial-build" all \
    --iso "$srcdir/UT2004.iso" \
    --patch "$srcdir/$_patchzip" \
    --zip "$srcdir/Stargate-Redial-Alliance-v$pkgver-win64.zip" \
    --sig "$srcdir/Stargate-Redial-Alliance-v$pkgver-win64.zip.ed25519" \
    --archive "$srcdir/$_sga" \
    --ffmpeg "$srcdir/$_ffmpeg.7z" \
    --sevenzip "$srcdir/7zr-$_sevenzr.exe" \
    --language "$_language" "${extra[@]}" \
    --game "$srcdir/game" --work "$srcdir/work"
}

package() {
  install -d "$pkgdir/opt/$pkgname"
  # verschieben statt kopieren: der Spielordner ist rund 8,5 GB groß
  mv "$srcdir/game" "$pkgdir/opt/$pkgname/game"
  cd "$srcdir/$_scripts"
  install -Dm755 stargate-redial "$pkgdir/usr/bin/stargate-redial"
  install -Dm755 stargate-redial-build "$pkgdir/usr/lib/$pkgname/stargate-redial-build"
  install -Dm755 stargate-redial-update "$pkgdir/usr/lib/$pkgname/stargate-redial-update"
  install -Dm755 stargate-redial-textures "$pkgdir/usr/lib/$pkgname/stargate-redial-textures"
  install -Dm644 stargate-redial.desktop "$pkgdir/usr/share/applications/stargate-redial.desktop"
  install -Dm644 stargate-redial.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/stargate-redial.svg"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  cd "$srcdir"
  # Hinweise und Lizenzen des Redial-Projekts (aus dem Release-Zip)
  local notice
  notice=$(bsdtar -tf "Stargate-Redial-Alliance-v$pkgver-win64.zip" | grep -m1 '/NOTICE.md$' || true)
  if [[ -n $notice ]]; then
    bsdtar -xf "Stargate-Redial-Alliance-v$pkgver-win64.zip" -C "$srcdir" "$notice" "${notice%NOTICE.md}licenses"
    install -Dm644 "$srcdir/$notice" "$pkgdir/usr/share/licenses/$pkgname/redial/NOTICE.md"
    cp -R "$srcdir/${notice%NOTICE.md}licenses" "$pkgdir/usr/share/licenses/$pkgname/redial/licenses"
  fi
}
