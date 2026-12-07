RCX GG BOT — Royal Gold & White UI

This package keeps the original RCX Python backend and API handlers. The web interface has been redesigned using the supplied RCX / RUPAM CHEAT X logo and a gold, white and black visual theme.

Pages:
- / and /login: member login and registration
- /dashboard: member guild requests, coupon redemption, activity and password change
- /index: public live service overview
- /admin-panel: administrator console

The admin UI calls existing RCX API routes for bot creation, account add/delete/refresh/pause/restart, pause-all, users, credits, coupons, notices and history. It does not import the REX backend. Controls for features that are not implemented by the RCX backend are intentionally not shown.

Deployment notes:
- Keep your Railway start command and environment configuration from the existing project.
- ADMIN_PASSWORD (required): set a strong value in Railway Variables. There is no fallback; the app exits at startup if it is unset.
- PORT is provided by Railway automatically; the web panel binds to it (defaults to 20000 locally).
- Start command: python main.py --autoload (skips the interactive terminal wizard and starts saved bots).
- The bundled JSON runtime state files have been reset to empty structures to avoid distributing account/device/session data. Existing production data should be backed up separately before replacing files.
- UI was syntax-checked as HTML/JavaScript text; test against your Railway environment before switching production traffic.

Persistent data (Railway Volume):
- All runtime state (accounts.json, users.json, coupons.json, notices.json, token_cache.json, devices.json, glory.json, clan_state.json, clan_history.json and teams/) is read from and written to DATA_DIR, which defaults to /data. See data_dir.py.
- On first start, any of the bundled JSON files that are missing from DATA_DIR are copied in once from the repository.
- To keep data across redeploys: in Railway open the service, then Settings (or Cmd+K "Add Volume"), create a Volume and set its mount path to /data. Without a volume, /data is ephemeral and state is lost on every deploy.
- To use another location, set DATA_DIR and mount the volume there.
- Back up existing production data before the first deploy, then upload it into the volume.
