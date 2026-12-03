# Demo Cafe — AR menu

A small, mobile-first restaurant menu. Tap a dish to rotate it in 3D. On a phone, tap **View on your table (AR)** to place it on a real table at life size. No app install.

Live demo (HTTPS): **https://ar-menu-demo-py6d.netlify.app/**

Scan `qr.png` (also at `/workspace/ar-menu-demo-qr/qr.png`) with a second phone to open that URL.

- Android (Chrome): WebXR or Scene Viewer, using the GLB
- iPhone (Safari): Quick Look, using the USDZ
- Desktop: 3D rotate only (AR needs a phone)

Help line on the page: *AR button dabayein, phone ko table par ghumaayein.*

## How to test

1. Open the live HTTPS URL on the phone, or scan the QR.
2. Tap **House Ramen**, **Classic Cheeseburger**, or **Pepperoni Pizza**.
3. Wait for the model to load, then tap **View on your table (AR)**.
4. Point the camera at a table and move the phone until the dish sits on the surface.

AR needs a physical device: Android with Google Play Services for AR (ARCore), or iPhone/iPad with Safari. It will not start in a desktop browser.

## Where this is hosted

The source is this public GitHub repo, including the scaled GLB and USDZ files. GitHub Pages could not be turned on from Actions (`Resource not accessible by integration` when creating the Pages site). To get `https://ibukharihassaan.github.io/ar-menu-demo/`, enable Pages once in the repo settings (Source: GitHub Actions) and re-run the **Decode models and deploy Pages** workflow.

Until then, the testable HTTPS site is the Netlify deploy above (project name `ar-menu-demo-py6d` because the exact name `ar-menu-demo` was already taken on Netlify). Team-login protection was turned off on this site so a second phone can open the QR without a Netlify account.

## Models

Free CC0 3D food models from [Mint](https://mint.gg/free-3d-models). See [ATTRIBUTION.md](ATTRIBUTION.md) for authors, links, licenses, and the real-world sizes used in AR.

A biryani plate was not found under a clear CC0 or CC-BY license with a direct GLB download, so a ramen bowl is used as the plated/bowl dish.

## Local preview

```bash
python3 -m http.server 8765
```

Then open `http://127.0.0.1:8765/`. AR still needs HTTPS on a phone.

This is a demo only. It does not track visitors and has no backend or secrets.
