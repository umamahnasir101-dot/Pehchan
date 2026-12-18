# Pehchan (پہچان): Identity & Recognition

A deep learning web app with two tools:

| Tool | What it does | Deep learning model |
|---|---|---|
| **Real or AI?** | Says whether an image is a real photo or made by AI | **EfficientNetB0** (ImageNet) fine-tuned with **transfer learning** on real photos vs Midjourney / DALL·E / Stable Diffusion / Nano Banana Pro images |
| **Rupee Note Reader** | Reads a Pakistani note (Rs 10 to 5000) and **speaks the value** in English or Urdu | **MobileNetV2** (Microsoft BankNote-Net) used for **transfer learning**, plus a neural classifier and an open-set check |

The app supports English and Urdu, lets users upload a photo or use the camera, and includes a Model Results page.

---

## Folder structure

```
pehchan/
├── app.py                 ← the web app
├── design.py              ← colours, styling, logo, illustrations
├── translations.py        ← all English + Urdu text
├── assets/                ← logo.jpg + logo_mark.png
├── requirements.txt
├── .streamlit/config.toml ← theme colours
├── models/                ← trained models (rupee model already included)
└── notebooks/
    ├── 1_train_ai_vs_real.ipynb    ← run this once in Colab
    └── 2_train_rupee_reader.ipynb  ← already trained (shows how)
```

---

## STEP 1: Train the "Real or AI" model in Google Colab (about 15 minutes)

1. Go to **colab.research.google.com**, then **File → Upload notebook**, and choose `notebooks/1_train_ai_vs_real.ipynb`.
2. Click **Runtime → Change runtime type → T4 GPU → Save**.
3. Click **Runtime → Run all**. If Google asks for permission, click **Run anyway**.
4. Wait for it to finish. A file called **`ai_model_files.zip`** downloads by itself.
5. Unzip it and copy **everything inside** into the `models` folder. That includes `ai_detector.tflite`, `ai_info.json`, the `samples` folder and the `.png` files.

The rupee model is already trained and included, so you don't need to do anything for it.

## STEP 2: Upload to GitHub

1. Go to **github.com**, then **New repository**. Name it `pehchan`, select **Public**, and click **Create repository**.
2. Click **"uploading an existing file"**.
3. Drag **all files and folders** from the project folder into the page, including `models`, `notebooks` and **`.streamlit`**.
   - `.streamlit` starts with a dot, so it may be hidden. On Mac, press `Cmd + Shift + .` in Finder to show it. On Windows, turn on **View → Hidden items**.
4. Click **Commit changes**.

## STEP 3: Put it online with Streamlit (free)

1. Go to **share.streamlit.io** and sign in with GitHub.
2. Click **Create app → Deploy a public app from GitHub**.
3. Repository: `your-username/pehchan`, Branch: `main`, Main file: `app.py`.
4. Click **Advanced settings** and choose **Python 3.12**.
5. Click **Deploy**. After 2 to 4 minutes you get a link like `pehchan.streamlit.app`.

## STEP 4: Test before your presentation

- Open the rupee tool and test it with **real notes**: 10, 20, 50, 100, 500, 1000 and 5000.
- Open "Real or AI?", go to **Samples** and click a few.
- Switch to **اردو** and check the voice works. Voice needs internet.

---

## Change the colours (one line)

1. In `design.py`, change `ACTIVE_PALETTE = "olive_rust"` to another palette name (e.g. `"chai_ink"`, `"truck_art"`, `"newsprint"`, `"navy_mustard"`, `"emerald_gold"`).
2. In `.streamlit/config.toml`, update the colours so they match:

Light palettes (olive_rust, chai_ink, newsprint, olive_sand) need `base = "light"`; dark ones need `base = "dark"`. Copy the matching colours from `design.py` (primary, bg, surface, text).

To change the name or any text, edit `translations.py`.

---

## Results

- **Rupee Note Reader:** 98.7% test accuracy on 223 unseen photos (7 classes). It also correctly rejects 95.5% of 23,695 foreign banknotes with a "not a Pakistani note" message.
- **Real or AI (v2):** the results appear in the app's *Model Results* page after Step 1.
- **Real or AI (v1, CIFAKE CNN):** 95.6% on CIFAKE's own test set, but it failed on modern internet images because of dataset bias (CIFAKE's real photos are old and blurry, its AI images come from one older generator). v2 was built to fix this.

## Honest limitations

- No model is 100% accurate. The app shows **"Not sure"** instead of guessing when confidence is low.
- The AI detector can still be fooled by brand-new AI generators, screenshots, or heavily edited images.
- The rupee reader works best with one note, good light, and the note filling most of the photo.

## Credits

- Real vs AI dataset: julienlucas/midjourney-dalle-sd-nanobananapro-dataset (Hugging Face, MIT license).
- CIFAKE dataset (v1 model): Bird, J.J. & Lotfi, A. (2023), *CIFAKE: Image Classification and Explainable Identification of AI-Generated Synthetic Images*.
- EfficientNet: Tan, M. & Le, Q. (2019), *EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks*.
- BankNote-Net: Oviedo et al., Microsoft AI for Good (2022), CDLA-Permissive-2.0 license.
