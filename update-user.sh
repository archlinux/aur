#!/usr/bin/env bash
# Atualiza o GambiarraInfinite V5 na pasta do usuário (sem root).
# Uso: update-user.sh <versão>   (ex.: 5.0.2)
set -euo pipefail

V="${1:?uso: update-user.sh <versão>}"
V="${V#v}"
BASE="${GAMBIARRA_RELEASE_BASE:-https://github.com/ArthurSimin/GambiarraInfinite/releases/download/v$V}"
DEST="${GAMBIARRA_UPDATE_DEST:-$HOME/.local/share/gambiarra-infinite/app}"

for tool in curl zstd tar; do
  command -v "$tool" >/dev/null || { echo "faltando: $tool" >&2; exit 1; }
done

TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT

echo "Baixando GambiarraInfinite V$V..."
curl -fsSL "$BASE/gambiarra-infinite-linux-portable-$V.tar.zst" -o "$TMP/portable.tar.zst"
tar --zstd -xf "$TMP/portable.tar.zst" -C "$TMP"
SRC="$TMP/gambiarra-infinite-$V"
[ -f "$SRC/main.js" ] || { echo "pacote de atualização inválido" >&2; exit 1; }

mkdir -p "$DEST"
cp -a --remove-destination "$SRC"/. "$DEST"/

curl -fsSL "$BASE/gambiarra-infinite-cli-linux-x64.zst" -o "$TMP/cli.zst"
zstd -dc "$TMP/cli.zst" > "$DEST/opencode-cli.new"
chmod 755 "$DEST/opencode-cli.new"
mv "$DEST/opencode-cli.new" "$DEST/opencode-cli"
chmod 755 "$DEST/warp-install.sh" "$DEST"/*.sh 2>/dev/null || true

VER="$("$DEST/opencode-cli" --version 2>/dev/null | awk '{print $NF}' | sed 's/^v//')"
printf '%s' "${VER:-5.0.0}" > "$DEST/opencode-cli.version"

if [ "${GAMBIARRA_SKIP_WHISPER:-0}" != "1" ] && [ ! -f "$DEST/deps/whisper/ggml-tiny.bin" ]; then
  install -d "$DEST/deps/whisper"
  curl -fsSL "${GAMBIARRA_WHISPER_MODEL_URL:-https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-tiny.bin}" \
    -o "$DEST/deps/whisper/ggml-tiny.bin"
fi
echo "OK: GambiarraInfinite V$V instalado em $DEST"