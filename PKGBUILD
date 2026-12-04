# Maintainer: Reasonance team
#
# Il pacchetto AUR `reasonance-bin`: installa il binario della release pubblicata su
# RSNNC/reasonance-build. Lo aggiorna da sé `release.yml` (job `aur`) a ogni versione MAGGIORE:
# `pkgver` e `sha256sums` qui sotto li riscrive la pipeline; nel repository valgono come modello.
# L'app riconosce di essere stata installata da qui (`/usr/bin`) e lascia gli aggiornamenti a pacman.

pkgname=reasonance-bin
pkgver=2.0.0
pkgrel=2
# Il vecchio Reasonance (TNASRLSB/reasonance) su AUR era arrivato alla 3.2.x: senza `epoch` pacman
# vedrebbe la 1.0.0 come più vecchia e non la proporrebbe mai a chi ha il pacchetto.
epoch=1
pkgdesc='Accessible IDE over agentic CLIs: chat, preview and voice instead of a terminal (prebuilt binary)'
arch=('x86_64')
url='https://github.com/RSNNC/reasonance-build'
# Reasonance: SANSEVIERIA Fair License 1.0 (source-available, titolare Davide Briani, 04/12/2026); i caratteri: OFL-1.1.
license=('LicenseRef-SANSEVIERIA-Fair-License-1.0' 'OFL-1.1')
depends=(
	'webkit2gtk-4.1'
	'gtk3'
	'libsoup3'
	'glib2'
	'cairo'
	'gdk-pixbuf2'
	'dbus'
	'alsa-lib'
	# I suoni di stato: la webview suona attraverso GStreamer, e il pezzo che manda l'audio
	# all'uscita (`autoaudiosink`) sta qui. Per `webkit2gtk-4.1` è solo facoltativo: senza, l'app
	# diceva «Failed to start the audio device» (EndeavourOS, 31/10/2026).
	'gst-plugins-good'
	'speech-dispatcher'
	'gcc-libs'
	'glibc'
)
optdepends=('espeak-ng: system voice for read-aloud through speech-dispatcher')
provides=('reasonance')
conflicts=('reasonance')
# Il binario arriva già ridotto all'osso dalla release: niente strip né pacchetto di debug.
options=('!strip' '!debug')
# Il tarball resta il PRIMO elemento: `aur.yml` riscrive solo la prima impronta. LICENSE e NOTICE vengono dalla repo
# pubblica (le release fino alla 2.0.0 non li hanno nel tarball); se cambiano lì, qui vanno aggiornate le impronte.
source=("reasonance-${pkgver}-linux-x86_64.tar.gz::https://github.com/RSNNC/reasonance-build/releases/download/v${pkgver}/reasonance-${pkgver}-linux-x86_64.tar.gz"
	"LICENSE::https://raw.githubusercontent.com/RSNNC/reasonance-build/main/LICENSE"
	"NOTICE::https://raw.githubusercontent.com/RSNNC/reasonance-build/main/NOTICE")
sha256sums=('9b631d2066520dba77e42d46c34c6a583fa00ae386ef9b463a828bdb3b209a3c'
	'3c56156a4a00a0c7ef2420518e9eda293377861bbd839f826275fb7fd0b9ad7b'
	'bf4ac4fa5a21110e1c085509629d52e3eb350a32ee8e6805c8e95797e4d3ad9e')

package() {
	# la licenza di Reasonance e l'avviso che identifica la release
	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
	cd "reasonance-${pkgver}-linux-x86_64"
	install -Dm755 reasonance "${pkgdir}/usr/bin/reasonance"
	# i caratteri dentro il binario (DM Sans, Azeret Mono): la licenza OFL vuole il suo testo accanto
	local ofl
	for ofl in licenze/OFL-*.txt; do
		install -Dm644 "${ofl}" "${pkgdir}/usr/share/licenses/${pkgname}/$(basename "${ofl}")"
	done
	local sz
	for sz in 32 64 128; do
		install -Dm644 "icons/${sz}x${sz}.png" \
			"${pkgdir}/usr/share/icons/hicolor/${sz}x${sz}/apps/com.reasonance.app.png"
	done
	install -dm755 "${pkgdir}/usr/share/applications"
	cat > "${pkgdir}/usr/share/applications/com.reasonance.app.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Name=Reasonance
Comment=Accessible IDE over agentic CLIs
Comment[it]=IDE accessibile sopra le CLI agentiche
Exec=/usr/bin/reasonance
Icon=com.reasonance.app
Terminal=false
Categories=Development;IDE;
StartupWMClass=Reasonance
EOF
}
