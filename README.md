# Bahi Bole (बही बोले)
दुकान का हिसाब बातों बातों में. A voice-first khata and stock app for Indian kirana shops. Works offline.

## Run with one command
```
docker compose up --build
```
Open http://localhost:3000. No API key or .env file is needed.

## Without Docker
```
python serve.py
```
(first run downloads the offline Hindi speech model once; after that no internet is needed)

## Notes
- Offline Hindi speech recognition: Shruti (runs in the browser). Without it, the app falls back to the browser's own voice input.
- Data stays on the device (browser storage).
