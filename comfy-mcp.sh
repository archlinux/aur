#!/bin/sh
# Wrapper for the ComfyUI MCP server installed in /opt/comfy-mcp/venv.
# Keep stdout clean: comfy-mcp speaks the MCP stdio protocol on it.
: "${COMFY_BIN:=/opt/comfy-mcp/venv/bin/comfy}"
export COMFY_BIN
exec /opt/comfy-mcp/venv/bin/comfy-mcp "$@"
