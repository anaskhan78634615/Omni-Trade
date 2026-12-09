# OmniTrade V1
Personal educational paper trading prototype. No real orders or broker credentials.

## Local demo
Run `python -m http.server 8000` from this directory and open http://localhost:8000. Choose Use local demo. Python HTTP server only serves static files; hosted Python endpoints are not available locally through this command.

## GitHub / Vercel
Upload this directory's contents to a private GitHub repository. Import the repository into Vercel as an Other project, with the root directory containing index.html. Configure environment variables OMNI_USER and OMNI_PASSWORD (a long unique password), then deploy. HTTPS is required for owner authentication outside localhost. The Python functions use the standard library. Deployment has not been verified on a live Vercel account. If deployment fails, inspect the build logs and verify Python function discovery and static output settings. Do not put passwords in source code. The static demo is intentionally accessible without login; authentication protects Python endpoints, not the entire website. No persistent private data is stored. For private hosting use platform access protection where available. Basic authentication is sent over HTTPS on each request, held only in page memory; reload to sign out. No application-level rate limiting or MFA is implemented.

## Install
Open deployed HTTPS URL in a compatible browser and use browser menu > Install app / Add to Home Screen. Offline static demo works after successful service worker caching. Python tests require connectivity.

## Features and limits
Mock OHLC and strict CSV adapter (header date,open,high,low,close; ascending ISO dates). Candle range and OHLC hover. Fixed SMA rule with adjustable parameters, browser and Python backtests, next-open fills, fees, open-price stop checks, mark-to-market ending equity, maximum drawdown. Manual virtual paper orders and replay. CSV reports and browser print to PDF. All trading state is session-only; theme persists. No arbitrary Python execution, external provider integration, live feeds, database, advanced indicator overlays or real orders. Results are educational and omit slippage, taxes, liquidity and intrabar stops. Not a production trading system.

## Tests
Run `python -m unittest discover -s tests` and `node --check app.js` if Node is installed.

## V2 market display
Market Watch and Charts now provide TradingView hosted ticker, quotes and advanced chart widgets, with selectable Indian instruments, search, timeframe and fullscreen controls. Internet access is required. No broker account or API key is used by these widgets. Exchange coverage, quote delay, symbol availability and widget controls are determined by TradingView. Widget data is not accessible to the simulation or Python engine; use mock data or an authorized historical CSV for those. The dashboard retains its independent simulation chart. External widgets are not cached offline. V1 authentication and storage limitations remain. Browser/device and external widget availability have not been verified.

## V3 update (supersedes V2 market-widget instructions)
External TradingView widgets removed. Independent Canvas chart supports synthetic instrument series, CSV import per symbol/timeframe, candles/line/area, SMA/EMA/Bollinger, simple-window RSI and MACD line, volume, range and fullscreen. Synthetic timeframe choices generate separate illustrative series, not actual resampled market candles. CSV is held in memory and is not automatically shared with backtesting; import the same file in API Manager for existing backtests. No live feed or broker connection. Existing V2 simulation and authentication limitations remain. Browser/device testing not performed.

## Login-first update (supersedes earlier demo instructions)
The login screen is the only initial UI. No demo bypass. Successful server authentication opens Dashboard; Logout reloads and clears in-memory credentials and workspace. Every reload requires login. Static assets remain publicly accessible; the Python backtest endpoint requires authentication. This is not a full private-site access gateway.

Local: run `python local_server.py` from the project root, enter a username and password, then open http://localhost:8000. Do not use `python -m http.server` because it cannot serve authentication. Vercel: set OMNI_USER and OMNI_PASSWORD in project environment variables and redeploy. Use HTTPS remotely. Offline login is not supported.

## V4 update
Chart CSV datasets are saved in browser localStorage per instrument/timeframe. Storage is device/browser specific, not encrypted or cloud-synced. Clearing site data deletes them. Select a saved chart and use the simulation/backtest button to load the same rows; this resets virtual positions and reports. Remove saved CSV deletes that chart dataset. API Manager shows saved dataset count. Mock and CSV adapters only; external live providers, automatic feed refresh, connection monitoring and credential integration are not implemented. No real orders. Login and PWA behavior remain unchanged. CSV accepts ISO dates or ISO local date/time, chronological unique rows, optional volume. Use matching timeframe; no automatic resampling.

## V5 CSV update
Original NSE index CSV imports directly in Charts, API Manager or Backtesting. Handles BOM, whitespace, quoted fields, English month dates, day-first numeric dates, ISO dates, newest-first ordering, shares traded and turnover. Identical duplicate rows are removed; conflicting duplicates rejected. Common BSE-style aliases supported but no BSE sample was tested. Choose 1D for daily NSE data; no resampling. Chart imports retain V4 browser storage. Direct Backtesting imports are session-only. Live market feeds are not implemented; use official exchange charts separately. No broker connection or real orders.

## V6 — educational data modes
Live Market page explicitly reports that the external feed is disconnected and links to public exchange websites. API Manager identifies the planned read-only provider. No external API authentication, credential collection, automatic live refresh or order execution is implemented. Original NSE CSV parsing and existing local storage remain unchanged. Backtesting displays the selected dataset date range. Browser/device testing is not performed.
