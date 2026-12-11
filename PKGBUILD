# Maintainer: lilikoi <jamilbio20[at]gmail[dot]com>
pkgname='chatgpt.sh'
pkgver=0.138.1
pkgrel=1
_commit=f46d265adf4018f42fec718a22b0363bb3ad8151
pkgdesc="Wrapper for ChatGPT, STT, and TTS. Features Ollama, Gemini, Anthropic, and more"
url='https://gitlab.com/fenixdragao/shellchatgpt'
arch=('any')
license=('GPL-3.0-or-later')
depends=('bash' 'curl' 'jq' 'bc')
makedepends=('git')
optdepends=(
	'xdg-utils: open files (xdg-open, open)'
	'sox: audio recorder (arecod and alsa-utils)'
	'ffmpeg: record audio, detect silence, and convert PCM to WAV'
	'mpv: audio player (sox, vlc, ffplay, afplay)'
	'xsel: copy output to clipboard (xclip)'
	'python-tiktoken: count tokens locally (OpenAI)'
	'python-markdown: strip markdown for TTS'
	'python-beautifulsoup4: strip markdown for TTS'
	'bat: render markdown (pygmentize, glow, mdcat, mdless)'
	'w3m: dump URL text (lynx, elinks, links)'
	'poppler: dump PDF as text (gs, abiword, ebook-convert)'
	'libreoffice: dump doc files as text'
	'xmlstarlet: extract text from RSS search results'
	'dialog: file picker (kdialog, zenity, vifm, ranger, nnn)'
	'yt-dlp: dump YouTube captions'
	'bash-completion: load the supplied bash completion'
)
source=("${pkgname}::git+${url}.git#commit=${_commit}")
sha256sums=('SKIP')

package() {
	cd "${pkgname}"
	install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/${pkgname}/LICENSE"
	install -Dm644 "man/${pkgname}.1" "${pkgdir}/usr/share/man/man1/${pkgname}.1"
	install -Dm644 "man/${pkgname}.txt" "$pkgdir/usr/share/doc/${pkgname}/${pkgname}.txt"
	install -Dm644 "man/${pkgname}.html" "$pkgdir/usr/share/doc/${pkgname}/${pkgname}.html"
	install -Dm644 "man/README.md" "$pkgdir/usr/share/doc/${pkgname}/${pkgname}.md"
	install -Dm644 "README.md" "$pkgdir/usr/share/doc/${pkgname}/README.md"
	install -Dm644 ".chatgpt.conf" "$pkgdir/usr/share/doc/${pkgname}/chatgpt.conf"
	install -Dm644 "comp/bash/${pkgname}" "$pkgdir/usr/share/bash-completion/completions/${pkgname}"
	install -Dm644 "comp/zsh/_${pkgname}" "$pkgdir/usr/share/zsh/site-functions/_${pkgname}"
	install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}
