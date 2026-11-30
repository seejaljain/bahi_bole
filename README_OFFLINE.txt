BAHI BOLE (बही बोले) - OFFLINE SETUP (hackathon demo)

1) With internet, ONE time:   python serve.py
   - Downloads the Shruti Hindi speech model (~32 MB) into models/hi/onnx/ and opens the app.
2) In Chrome (http://localhost:8000/Bahi_Bole.html): tap "Offline mic (Shruti)" once to load the model, then speak.
   Optional: Chrome menu > Install app.
3) Demo: switch Wi-Fi OFF and reload. Everything works: app, fonts, speech engine, model are all inside this folder.
   (serve.py is only a local server on your own laptop; it does not use the internet.)

Folders: vendor/ = speech runtime (onnxruntime-web + shruti-onnx), fonts/ = Kalam, Mukta, Yatra One,
models/ = Shruti model (filled by the script), sw.js + manifest.json = offline install.
Credits: Shruti by Udgam Labs (Apache-2.0); ONNX Runtime Web (MIT).
