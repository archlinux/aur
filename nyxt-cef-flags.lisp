# ============================================================================
# Nyxt CEF Runtime Flags
# ============================================================================
# These switches are baked into the CEF command line at BUILD time.
#
# DESIGN NOTE: You have two mutually exclusive paths to privacy here.
# Path 1 (Default): The Surgical Approach. Keeps background networking alive
#                   for DRM/SafeBrowsing, but surgically kills Google telemetry.
# Path 2 (Commented out below): The Nuclear Option. Kills ALL background
#                   networking. This breaks Widevine DRM and auto-updates.
#
# If you enable Path 2, the flags in Path 1 become technically redundant
# and should be commented out.
# ============================================================================

# --- PATH 1: THE SURGICAL APPROACH (Active by default) ---

# UI: traditional always-visible scrollbars
--disable-features=OverlayScrollbar

# Privacy: stop form-structure uploads to Google
--disable-features=AutofillServerCommunication

# Privacy: no speculative DNS resolution of page links
--dns-prefetch-disable

# Privacy: stop Chromium from pre-opening TCP/SSL sockets to search engines
--disable-features=PreconnectToSearch

# Privacy: stop sending URLs to Google for page-load optimization hints / AI models
--disable-features=OptimizationHintsFetching,OptimizationGuideModelDownloading

# Privacy: disable Google Translate text scraping
--disable-features=Translate

# Privacy: stop local network spam from Chromecast discovery
--disable-features=MediaRouter

# Privacy: disable HTML5 hyperlink auditing pings
--no-pings

# Privacy: kill Google Safe Browsing (surveillance/telemetry pipeline)
# NOTE: Command-line flags alone are insufficient because the component
# updater (needed for Widevine DRM) also delivers Safe Browsing lists.
# You MUST also block these domains in /etc/hosts or via DNS:
#   safebrowsing.googleapis.com
#   safebrowsing-cache.google.com
#   sb-ssl.google.com
--safebrowsing-disable-auto-update
--disable-features=SafeBrowsing,EnhancedSafeBrowsing

# Privacy: stop the background component updater from phoning home
# (CAVEAT: Aligns with ungoogled-chromium, but breaks Widevine DRM auto-updates)
#--disable-component-update


# --- PATH 2: THE NUCLEAR OPTION (Alternative) ---
# To use this, comment out ALL the Path 1 flags above, and uncomment this line.
# CAUTION: This disables several subsystems which run network requests in the
# background. It will break Netflix/Spotify DRM, OCSP/CRL updates, and
# SafeBrowsing auto-updates.
#--disable-background-networking
