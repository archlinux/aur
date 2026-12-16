#!/usr/bin/env bash
set -uo pipefail

VERSION="1.2.0"
DEFAULT_MODE="area"
DEFAULT_PREFIX="Screenshot"
DEFAULT_LOCATION="$HOME/Screenshots"
LOGFILE="${XDG_CACHE_HOME:-$HOME/.cache}/hyprland-screenshot.log"
PIDFILE="${XDG_RUNTIME_DIR:-/tmp}/hyprland-screenshot.pid"

mkdir -p "$(dirname "$LOGFILE")"
echo -e "\n=== $(date '+%F %T.%3N') - Starting screenshot (v$VERSION) ===" >> "$LOGFILE"

# === Track temp resources and background helpers for guaranteed cleanup ===
FREEZE_PID=""
FREEZE_FIFO=""
SELECT_FIFO=""
HYPRSELECT_ACTIVE=""

cleanup() {
  if [[ -n "$HYPRSELECT_ACTIVE" ]]; then
    hyprctl hyprselect cancel >/dev/null 2>&1 || true
    HYPRSELECT_ACTIVE=""
  fi
  [[ -n "$SELECT_FIFO" ]] && rm -f "$SELECT_FIFO"
  if [[ -n "$FREEZE_PID" ]] && kill -0 "$FREEZE_PID" 2>/dev/null; then
    kill "$FREEZE_PID" 2>/dev/null || true
    wait "$FREEZE_PID" 2>/dev/null || true
  fi
  [[ -n "$FREEZE_FIFO" ]] && rm -f "$FREEZE_FIFO"
  if [[ -f "$PIDFILE" ]] && [[ "$(cat "$PIDFILE" 2>/dev/null || true)" == "$$" ]]; then
    rm -f "$PIDFILE"
  fi
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM

# === Kill only a previous active instance (via PID file, never pgrep -f) ===
if [[ -f "$PIDFILE" ]]; then
  old_pid=$(cat "$PIDFILE" 2>/dev/null || true)
  if [[ -n "$old_pid" && "$old_pid" != "$$" && "$old_pid" =~ ^[0-9]+$ ]] && kill -0 "$old_pid" 2>/dev/null; then
    echo "Killing previous instance: $old_pid" >> "$LOGFILE"
    kill -TERM "$old_pid" 2>/dev/null || true
    sleep 0.05
  fi
fi
echo "$$" > "$PIDFILE"

# === Default config ===
MODE="$DEFAULT_MODE"
LOCATION="$DEFAULT_LOCATION"
PREFIX="$DEFAULT_PREFIX"
FILENAME_OVERRIDE=""
SOUND_ENABLED="true"
QUIET="false"
FREEZE="true"
USE_PLUGIN="true"

# === Emoji / Notification Icon Check ===
EMOJI_CAM=""
EMOJI_ERR=""
if command -v fc-list >/dev/null 2>&1 && [[ -n "$(fc-list :charset=1f4f8 2>/dev/null || true)" ]]; then
  EMOJI_CAM="📸 "
  EMOJI_ERR="❌ "
fi

notify_err() {
  local title="$1"
  local body="${2:-}"
  echo "ERROR: $title${body:+ - $body}" >> "$LOGFILE"
  if [[ "$QUIET" == "false" ]] && command -v notify-send &>/dev/null; then
    notify-send -u critical -a Screenshot -i dialog-error "${EMOJI_ERR}${title}" "$body"
  fi
}

# === Dependency check ===
REQUIRED_COMMANDS=(grim slurp wl-copy hyprctl jq)
for cmd in "${REQUIRED_COMMANDS[@]}"; do
  if ! command -v "$cmd" &>/dev/null; then
    echo "⚠️  Required command '$cmd' not found. Please install it before running this script." >&2
    echo "Missing dependency: $cmd" >> "$LOGFILE"
  fi
done

# === Help ===
print_help() {
  cat <<EOF
Usage: $(basename "$0") [OPTIONS]

Options:
  -m, --mode       MODE        Screenshot mode: area, window, monitor, all (default: $DEFAULT_MODE)
  -l, --location   PATH        Output directory (default: $DEFAULT_LOCATION)
  -p, --prefix     PREFIX      Prefix before timestamp (default: $DEFAULT_PREFIX)
  -n, --name       NAME        Full custom filename (no timestamp)
  -s, --sound      on|off      Enable or disable shutter sound (default: on)
      --freeze                 Freeze screen with wayfreeze when plugin is not loaded (default: on)
      --no-freeze              Disable screen freeze during slurp fallback
      --no-plugin              Skip hyprselect compositor plugin even if loaded
  -q, --quiet                  Suppress notifications
  -v, --version                Print version and exit
  -h, --help                   Show this help message and exit
EOF
  exit 0
}

# === Parse CLI args ===
while [[ "$#" -gt 0 ]]; do
  case "$1" in
    -m|--mode) MODE="${2:?Missing value for $1}"; shift ;;
    -l|--location) LOCATION="${2:?Missing value for $1}"; shift ;;
    -p|--prefix) PREFIX="${2:?Missing value for $1}"; shift ;;
    -n|--name) FILENAME_OVERRIDE="${2:?Missing value for $1}"; shift ;;
    -s|--sound)
      case "${2:-}" in
        on|enable) SOUND_ENABLED="true" ;;
        off|disable) SOUND_ENABLED="false" ;;
        *) echo "❌ Invalid sound option: ${2:-}" >&2; print_help ;;
      esac
      shift ;;
    --freeze) FREEZE="true" ;;
    --no-freeze) FREEZE="false" ;;
    --no-plugin) USE_PLUGIN="false" ;;
    -q|--quiet) QUIET="true" ;;
    -v|--version) echo "hyprland-screenshot v$VERSION"; exit 0 ;;
    -h|--help) print_help ;;
    *) echo "Unknown option: $1" >&2; print_help ;;
  esac
  shift
done

echo "Mode: $MODE | Plugin: $USE_PLUGIN | Freeze: $FREEZE | Sound: $SOUND_ENABLED" >> "$LOGFILE"

# === Determine filename ===
mkdir -p "$LOCATION"
if [[ -n "$FILENAME_OVERRIDE" ]]; then
  FILENAME="$LOCATION/$FILENAME_OVERRIDE"
else
  TIMESTAMP=$(date '+%F_%H-%M-%S-%3N')
  FILENAME="$LOCATION/${PREFIX}-$TIMESTAMP.png"
fi
echo "Saving to: $FILENAME" >> "$LOGFILE"

# === Helper: find monitor currently under mouse cursor ===
get_cursor_monitor() {
  local cursor monitors monitor=""
  cursor=$(hyprctl cursorpos -j 2>>"$LOGFILE" || true)
  monitors=$(hyprctl monitors -j 2>>"$LOGFILE" || true)

  if [[ -n "$cursor" && -n "$monitors" ]]; then
    monitor=$(jq -nr --argjson c "$cursor" --argjson ms "$monitors" '
      $ms[]
      | select((.disabled // false) == false)
      | (if ((.transform // 0) % 2) == 1
           then {w: (.height / (.scale // 1)), h: (.width / (.scale // 1))}
           else {w: (.width / (.scale // 1)),  h: (.height / (.scale // 1))}
         end) as $dim
      | select($c.x >= .x and $c.x < (.x + $dim.w) and $c.y >= .y and $c.y < (.y + $dim.h))
      | .name
    ' 2>>"$LOGFILE" | head -n1)
  fi

  # Fallback 1: Hyprland's focused monitor (never index monitors array by .id!)
  if [[ -z "$monitor" && -n "$monitors" ]]; then
    monitor=$(printf '%s\n' "$monitors" | jq -r '.[] | select(.focused == true) | .name' 2>>"$LOGFILE" | head -n1)
  fi

  # Fallback 2: activewindow's monitor matched by .id == .monitor
  if [[ -z "$monitor" && -n "$monitors" ]]; then
    local mon_id
    mon_id=$(hyprctl activewindow -j 2>>"$LOGFILE" | jq -r '.monitor // empty' 2>>"$LOGFILE" || true)
    if [[ -n "$mon_id" ]]; then
      monitor=$(printf '%s\n' "$monitors" | jq -r --argjson id "$mon_id" '.[] | select(.id == $id) | .name' 2>>"$LOGFILE" | head -n1)
    fi
  fi

  printf '%s\n' "$monitor"
}

# === Helper: check whether the hyprselect compositor plugin is loaded ===
hyprselect_available() {
  [[ "$USE_PLUGIN" == "true" ]] && [[ "$(hyprctl hyprselect ping 2>/dev/null | tr -d '[:space:]')" == "pong" ]]
}

# === Helper: live zero-freeze area selection via hyprselect plugin (sets GEOM directly in main shell) ===
select_area_hyprselect() {
  GEOM=""
  SELECT_FIFO=$(mktemp -u "${XDG_RUNTIME_DIR:-/tmp}/hyprselect.XXXXXX")
  mkfifo "$SELECT_FIFO"
  exec 4<>"$SELECT_FIFO"

  local resp
  resp=$(hyprctl hyprselect start "$SELECT_FIFO" 2>>"$LOGFILE" | tr -d '\r\n' || true)
  if [[ "$resp" != "ok" ]]; then
    echo "hyprselect start failed: $resp" >> "$LOGFILE"
    exec 4>&-
    rm -f "$SELECT_FIFO"
    SELECT_FIFO=""
    return 1
  fi

  HYPRSELECT_ACTIVE="1"
  local line="" rc=0
  while true; do
    rc=0
    IFS= read -r -t 0.2 line <&4 || rc=$?
    if [[ "$rc" -eq 0 || "$rc" -le 128 ]]; then
      break
    fi
  done
  HYPRSELECT_ACTIVE=""

  exec 4>&-
  rm -f "$SELECT_FIFO"
  SELECT_FIFO=""

  if [[ "$line" != "cancelled" && -n "$line" ]]; then
    GEOM="$line"
  fi
  return 0
}

# === Helper: start wayfreeze and wait until all outputs are frozen (fast-fail if it exits) ===
start_wayfreeze() {
  FREEZE_FIFO=$(mktemp -u "${XDG_RUNTIME_DIR:-/tmp}/hyprland-screenshot-freeze.XXXXXX")
  mkfifo "$FREEZE_FIFO"
  exec 3<>"$FREEZE_FIFO"
  wayfreeze --hide-cursor --after-freeze-cmd "printf 'ready\n' > '$FREEZE_FIFO'" 3>&- >>"$LOGFILE" 2>&1 &
  FREEZE_PID=$!

  local ready="" i
  for ((i = 0; i < 40; i++)); do
    if IFS= read -r -t 0.05 ready <&3; then
      break
    fi
    if ! kill -0 "$FREEZE_PID" 2>/dev/null; then
      echo "wayfreeze exited early before freezing" >> "$LOGFILE"
      break
    fi
  done

  exec 3>&-
  rm -f "$FREEZE_FIFO"
  FREEZE_FIFO=""
  [[ "$ready" == "ready" ]]
}

stop_wayfreeze() {
  if [[ -n "$FREEZE_PID" ]] && kill -0 "$FREEZE_PID" 2>/dev/null; then
    kill "$FREEZE_PID" 2>/dev/null || true
    wait "$FREEZE_PID" 2>/dev/null || true
  fi
  FREEZE_PID=""
}

# === Take screenshot ===
case "$MODE" in
  area)
    GEOM=""
    USED_PLUGIN="false"
    if hyprselect_available; then
      echo "Using hyprselect compositor plugin (live zero-freeze selection)" >> "$LOGFILE"
      if select_area_hyprselect; then
        USED_PLUGIN="true"
      else
        echo "Falling back to slurp after hyprselect start error" >> "$LOGFILE"
      fi
    fi

    # Fallback to wayfreeze + slurp when hyprselect plugin is not loaded
    if [[ "$USED_PLUGIN" == "false" ]]; then
      if [[ "$FREEZE" == "true" ]] && command -v wayfreeze &>/dev/null; then
        echo "Freezing screen with wayfreeze before slurp" >> "$LOGFILE"
        if ! start_wayfreeze; then
          echo "wayfreeze did not signal ready; proceeding without freeze" >> "$LOGFILE"
          stop_wayfreeze
        fi
      elif [[ "$FREEZE" == "true" ]]; then
        echo "wayfreeze not installed; running unfrozen slurp" >> "$LOGFILE"
      fi

      GEOM=$(slurp 2>>"$LOGFILE" || true)
    fi

    if [[ -z "$GEOM" ]]; then
      stop_wayfreeze
      notify_err "Screenshot cancelled" "No area selected"
      exit 1
    fi
    if [[ ! "$GEOM" =~ ^-?[0-9]+,-?[0-9]+[[:space:]]+[1-9][0-9]*x[1-9][0-9]*$ ]]; then
      stop_wayfreeze
      notify_err "Invalid region" "$GEOM"
      exit 1
    fi

    # Let compositor unmap slurp's selection overlay before grim captures the selected region
    [[ -n "$FREEZE_PID" ]] && sleep 0.03
    grim -g "$GEOM" "$FILENAME" 2>>"$LOGFILE"
    grim_rc=$?
    stop_wayfreeze

    if [[ "$grim_rc" -ne 0 || ! -s "$FILENAME" ]]; then
      rm -f "$FILENAME"
      notify_err "Screenshot failed" "grim failed to capture region"
      exit 1
    fi
    wl-copy --type image/png < "$FILENAME" >/dev/null 2>&1
    ;;

  window)
    ACTIVE=$(hyprctl activewindow -j 2>>"$LOGFILE" || true)
    GEOM=$(printf '%s\n' "$ACTIVE" | jq -r '
      select(.address != null and .size[0] > 0 and .size[1] > 0)
      | "\(.at[0]),\(.at[1]) \(.size[0])x\(.size[1])"
    ' 2>>"$LOGFILE" || true)
    if [[ -z "$GEOM" ]]; then
      notify_err "Screenshot failed" "No active window"
      exit 1
    fi
    if ! grim -g "$GEOM" "$FILENAME" 2>>"$LOGFILE" || [[ ! -s "$FILENAME" ]]; then
      rm -f "$FILENAME"
      notify_err "Screenshot failed" "grim failed to capture active window"
      exit 1
    fi
    wl-copy --type image/png < "$FILENAME" >/dev/null 2>&1
    ;;

  monitor)
    MONITOR=$(get_cursor_monitor)
    echo "Selected monitor: $MONITOR" >> "$LOGFILE"
    if [[ -z "$MONITOR" ]]; then
      notify_err "Screenshot failed" "Could not determine target monitor"
      exit 1
    fi
    if ! grim -o "$MONITOR" "$FILENAME" 2>>"$LOGFILE" || [[ ! -s "$FILENAME" ]]; then
      rm -f "$FILENAME"
      notify_err "Screenshot failed" "grim failed on monitor $MONITOR"
      exit 1
    fi
    wl-copy --type image/png < "$FILENAME" >/dev/null 2>&1
    ;;

  all)
    if ! grim "$FILENAME" 2>>"$LOGFILE" || [[ ! -s "$FILENAME" ]]; then
      rm -f "$FILENAME"
      notify_err "Screenshot failed" "grim failed to capture all monitors"
      exit 1
    fi
    wl-copy --type image/png < "$FILENAME" >/dev/null 2>&1
    ;;

  *)
    notify_err "Invalid screenshot mode: $MODE"
    exit 1
    ;;
esac

# === Play shutter sound ===
if [[ "$SOUND_ENABLED" == "true" ]] && command -v canberra-gtk-play &>/dev/null; then
  canberra-gtk-play -i camera-shutter -d "screenshot" >/dev/null 2>&1 &
fi

# === Notification ===
if [[ "$QUIET" == "false" && -f "$FILENAME" ]] && command -v notify-send &>/dev/null; then
  (
    action=$(notify-send -u normal -a Screenshot -i "$FILENAME" \
      --action=open="Open Image" \
      --action=folder="Show Folder" \
      "${EMOJI_CAM}Screenshot ($MODE) saved!" "$(basename "$FILENAME")")
    case "$action" in
      open)   xdg-open "$FILENAME" ;;
      folder) xdg-open "$(dirname "$FILENAME")" ;;
    esac
  ) &>/dev/null &
elif [[ "$QUIET" == "false" && ! -f "$FILENAME" ]]; then
  notify_err "Screenshot failed" "No file created"
  exit 1
fi

echo "✅ Done!" >> "$LOGFILE"
