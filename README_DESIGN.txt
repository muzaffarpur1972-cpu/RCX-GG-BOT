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
- Set a strong ADMIN_PASSWORD in Railway Variables before public deployment. The source currently contains a legacy fallback value; change it before deployment.
- The bundled JSON runtime state files have been reset to empty structures to avoid distributing account/device/session data. Existing production data should be backed up separately before replacing files.
- UI was syntax-checked as HTML/JavaScript text; test against your Railway environment before switching production traffic.
