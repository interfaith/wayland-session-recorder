"""Firefox profile helpers for kiosk captures.

Kiosk mode hides the browser chrome but not the page chrome: a YouTube watch
page still has a masthead, a metadata column, comments and related videos, and
the player occupies part of the viewport. These helpers build a throwaway
profile whose userContent.css pins the player to the whole viewport, so a
capture is effectively fullscreen without needing a click or a keyboard.
"""

from pathlib import Path

USER_JS = (
    'user_pref("media.autoplay.default", 0);\n'
    'user_pref("media.autoplay.blocking_policy", 0);\n'
    'user_pref("toolkit.legacyUserProfileCustomizations.stylesheets", true);\n'
)

PLAYER_FULLSCREEN_CSS = """
@-moz-document domain("youtube.com") {
  #masthead-container, ytd-watch-metadata, #secondary, #comments,
  #related, ytd-watch-next-secondary-results-renderer { display: none !important; }
  ytd-watch-flexy #columns, ytd-watch-flexy #primary,
  #player-container, #player, #movie_player {
    position: fixed !important; inset: 0 !important;
    width: 100vw !important; height: 100vh !important;
    max-width: none !important; max-height: none !important;
    margin: 0 !important; padding: 0 !important; z-index: 9999 !important;
  }
  body { overflow: hidden !important; margin: 0 !important; }
}
"""


def write_profile(prof: str | Path) -> Path:
    """Populate a directory as a Firefox profile with autoplay and fullscreen CSS."""
    path = Path(prof)
    path.mkdir(parents=True, exist_ok=True)
    (path / "user.js").write_text(USER_JS)
    (path / "chrome").mkdir(exist_ok=True)
    (path / "chrome" / "userContent.css").write_text(PLAYER_FULLSCREEN_CSS)
    return path


def kiosk_command(prof: str | Path, url: str) -> str:
    """Firefox command line that opens url fullscreen from the given profile."""
    return f"firefox --no-remote --profile {prof} --kiosk {url}"
