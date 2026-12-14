---
name: gogo_hotel_price_compare
description: Compare GoGo周边游 package prices against Ctrip/Meituan/Fliggy/Trip.com for the same hotel and date, using the Guangzhou server browser and API interception. Use when the user asks to check competitor OTA prices or build hotel price comparison.
---

# GoGo hotel price comparison

## Our price first

- Get our live price from the server query service: `http://111.230.136.47/query?product_id=<id>` (interface price `api_price`) and `/search?hotel=<name>`.
- Record title price and interface price separately; compare with the interface price.

## Channel reality (tested 2026-12-12, Guangzhou server IP)

- Ctrip (hotels.ctrip.com): redirects server IP to login page. No prices without a logged-in account.
- Meituan (hotel.meituan.com): 403 Forbidden from server IP and from Muse VM.
- Fliggy (hotel.fliggy.com): homepage loads; hotel search/prices untested, likely needs interaction.
- Trip.com (Ctrip overseas): hotel page loads with check-in/check-out dates, but room rates did not render in headless test (only fees/breakfast prices). Worth retrying with scrolling + rate API capture.
- Scrapling (installed at ~/workspace/scrapling-test/venv): good for public pages and Markdown extraction; OTA prices are dynamic JS/API data, plain fetch gets no rates. Stealth browser fails through Muse VM egress proxy.
- Ctrip price API (from Douyin tutorial 7512848622904429858, 2026-12-12): `POST m.ctrip.com/restapi/soa2/31454/json/fetchHotelList`, data at `data.hotelList[]` with `hotelInfo`/`roomInfo`; method is DrissionPage driving real Chrome and intercepting that JSON. Works from home broadband IP; server IP gets login wall (desktop) or stuck loading (mobile page, tested 2026-12-12).

## Method

1. Run probes on the Guangzhou server (root@111.230.136.47, key ~/.ssh/id_ed25519, explicit UserKnownHostsFile), Playwright venv /root/gogo/venv, Chrome /root/gogo/chrome-linux64/chrome. Probe scripts: /root/gogo/ota_probe.py, /root/gogo/trip_probe.py.
2. Capture JSON responses while the page loads (same technique as ziwoyou room-calendar interception); prices live in API responses, not HTML.
3. Compare like for like: same date, same room type, same inclusions (breakfast/dinner), taxes and cancellation terms noted. A room-only OTA price vs our breakfast+dinner package is not a valid comparison; say so.
4. Never log in with the user's personal OTA accounts or solve captchas to force prices; if a channel needs login, report it as blocked and ask the user.
5. Report per channel: price found / blocked / no rate, with date and room type. Do not present filter-range prices or fee prices as room rates.

## Home-PC template tool (chosen route, 2026-12-12)

- Server IP cannot get Ctrip/Meituan rates; run comparison on the user's home computer (home broadband IP) instead. Cloudflare tunnel and the VPN do not change the server egress IP; no reliable free residential IP.
- v1 package: `~/workspace/gogo-price-compare.zip` (source `~/workspace/gogo-price-compare/price_compare.py`). Input hotel name, check-in date, our price; it checks Ctrip/Qunar/Fliggy/Meituan in sequence and saves `results.csv`.
- Prerequisites on the home PC: Python 3.10+ with Add to PATH, Chrome; run `install.bat` once (DrissionPage), then `run.bat`. First run: log in to each platform in the opened browser (Meituan requires login); login state persists in `chrome_profile` across shutdowns.
- v1 is untested on the user's PC; first-run failures come back as window screenshots for targeted fixes. Only after it runs: 14-hotel batch, daily schedule, upload to server for comparison alerts.
- Alternative: GrokBot on the home PC checking manually; handover text at `~/workspace/goals/gogo/files/GrokBot比价方法交接_20261212.md`.
