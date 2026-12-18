"""
Pehchan (پہچان) — AI Vision Toolkit
Deep Learning Lab Project

Tool 1: Real vs AI image detector  (custom CNN trained on CIFAKE)
Tool 2: Pakistani rupee note reader with voice  (MobileNetV2 BankNote-Net features + neural classifier)

Run locally:   streamlit run app.py
"""

import io
import json
import threading
from pathlib import Path

import numpy as np
import streamlit as st
import streamlit.components.v1 as components
from PIL import Image, ImageOps

import design as D
from translations import SPOKEN, UNSURE_SPOKEN, t

st.set_page_config(page_title="Pehchan · Identity & Recognition", page_icon=Image.open(Path(__file__).parent / "assets" / "logo_mark.png"), layout="wide",
                   initial_sidebar_state="collapsed")

ROOT = Path(__file__).parent
MODELS = ROOT / "models"
CURRENCY_MODEL = MODELS / "currency_model.tflite"
CURRENCY_INFO = MODELS / "currency_info.json"
AI_MODEL = MODELS / "ai_detector.tflite"
AI_INFO = MODELS / "ai_info.json"
SAMPLES = MODELS / "samples"

# Decision thresholds (the app says "not sure" instead of guessing)
AI_FAKE_AT = 0.65      # P(AI) >= this  -> AI-generated
AI_REAL_AT = 0.35      # P(AI) <= this  -> real photo
NOTE_MIN_CONF = 0.60   # below this the note reader says "not sure"


# =============================================================== model helpers
_lock = threading.Lock()


@st.cache_resource(show_spinner=False)
def load_tflite(path: str):
    try:
        from ai_edge_litert.interpreter import Interpreter
    except ImportError:  # fallback if LiteRT is not installed
        import tensorflow as tf
        Interpreter = tf.lite.Interpreter
    interp = Interpreter(model_path=path)
    interp.allocate_tensors()
    return interp


def run_tflite(path: Path, batch: np.ndarray) -> np.ndarray:
    interp = load_tflite(str(path))
    inp = interp.get_input_details()[0]
    out = interp.get_output_details()[0]
    results = []
    with _lock:
        for x in batch:
            interp.set_tensor(inp["index"], x[None].astype(np.float32))
            interp.invoke()
            results.append(interp.get_tensor(out["index"])[0].copy())
    return np.array(results)


@st.cache_data(show_spinner=False)
def read_json(path: str):
    p = Path(path)
    return json.loads(p.read_text()) if p.exists() else None


def open_image(data) -> Image.Image:
    img = Image.open(data)
    img = ImageOps.exif_transpose(img)  # fix phone photo rotation
    return img.convert("RGB")


def predict_ai(img: Image.Image) -> float:
    """Returns probability that the image is AI-generated.

    v2 model (224x224, EfficientNetB0): resize to 256x256, centre-crop 224 (same as training).
    v1 model (32x32 CNN): resize straight to 32x32.
    """
    size = int(load_tflite(str(AI_MODEL)).get_input_details()[0]["shape"][1])
    if size >= 64:
        load = int(round(size * 256 / 224))
        big = np.asarray(img.resize((load, load), Image.Resampling.BILINEAR, reducing_gap=3.0), dtype=np.float32)
        off = (load - size) // 2
        x = big[off:off + size, off:off + size, :]
    else:
        x = np.asarray(img.resize((size, size), Image.Resampling.LANCZOS), dtype=np.float32)
    flipped = x[:, ::-1, :]
    probs = run_tflite(AI_MODEL, np.stack([x, flipped])).ravel()  # test-time augmentation
    return float(probs.mean())


@st.cache_resource(show_spinner=False)
def load_reference():
    return np.load(MODELS / "pkr_reference.npy").astype(np.float32)  # normalised embeddings of training notes


def predict_note(img: Image.Image):
    """Returns (classes, probabilities, similarity).

    similarity = how close the photo is to real Pakistani notes the model has seen
    (cosine similarity in the 256-d MobileNetV2 feature space). Low = probably not a PKR note.
    """
    info = read_json(str(CURRENCY_INFO))
    classes = info["classes"]
    views = [img]
    if img.height > img.width:  # portrait photo: the note may be standing up
        views += [img.rotate(90, expand=True), img.rotate(-90, expand=True)]
    interp = load_tflite(str(CURRENCY_MODEL))
    inp = interp.get_input_details()[0]
    outs = interp.get_output_details()
    ref = load_reference()
    best = None
    with _lock:
        for v in views:
            x = np.asarray(v.resize((224, 224), Image.Resampling.BILINEAR), dtype=np.float32)[None] / 255.0
            interp.set_tensor(inp["index"], x)
            interp.invoke()
            got = {int(o["shape"][-1]): interp.get_tensor(o["index"])[0].copy() for o in outs}
            emb, probs = got[256], got[len(classes)]
            sim = float((ref @ (emb / np.linalg.norm(emb))).max())
            if best is None or sim > best[2]:
                best = (classes, probs, sim)
    return best


@st.cache_data(show_spinner=False)
def speak(text: str, lang: str):
    from gtts import gTTS
    buf = io.BytesIO()
    gTTS(text=text, lang=lang).write_to_fp(buf)
    return buf.getvalue()


# =============================================================== state & nav
ss = st.session_state
ss.setdefault("page", "home")
ss.setdefault("last_page", "home")
ss.setdefault("ai_sample", None)
ss.setdefault("nonce", 0)
ss.setdefault("lang_ctrl", "English")

LANG_OPTIONS = ["English", "اردو"]
if ss.get("lang_ctrl") not in LANG_OPTIONS:  # user clicked the selected pill again
    ss.lang_ctrl = ss.get("_lang_prev", "English")
ss._lang_prev = ss.lang_ctrl
L = "ur" if ss.lang_ctrl == "اردو" else "en"


def go(page):
    ss.page = page


def html(s: str):
    st.markdown(s, unsafe_allow_html=True)


html(D.css(L))
html(D.css_extra(L))

if ss.page != ss.last_page:  # scroll to top when moving to another page
    ss.last_page = ss.page
    _scroll_js = (
        "<script>const d=window.parent.document;"
        "for(const s of ['[data-testid=\"stMain\"]','section.main','[data-testid=\"stAppViewContainer\"]']){const e=d.querySelector(s); if(e) e.scrollTo({top:0,behavior:'smooth'});}"
        "window.parent.scrollTo({top:0,behavior:'smooth'});</script>")
    if hasattr(st, "iframe"):
        st.iframe(_scroll_js, height=1)
    else:
        components.html(_scroll_js, height=0)


# =============================================================== shared UI
def top_bar():
    c1, c2 = st.columns([3, 1.25], vertical_alignment="center")
    with c1:
        html(f"""<div class="pc-brand"><img class="pc-mark" src="{D.img_b64('logo_mark.png')}" alt="logo"/>
            <div><div class="name">Pehchan<span class="ur">پہچان</span></div>
            <div class="sub">Identity &amp; Recognition</div></div></div>""")
    with c2:
        st.segmented_control(t("lang_label", L), LANG_OPTIONS, key="lang_ctrl", label_visibility="collapsed",
                             width="stretch")


def home_button(where):
    st.button(t("home", L), key=f"home_{where}", on_click=go, args=("home",), icon=":material/home:")


def page_head(banner_fn, kicker_key, title, sub):
    html(banner_fn(t(kicker_key, L), title, sub))


def page_end():
    st.write("")
    home_button("bottom")
    footer()


def footer():
    html(f'''<div class="pc-footer pc-text" style="text-align:center">
        <div class="pc-foot-art"><img src="{D.img_b64('logo_mark.png')}" alt=""/><b style="color:var(--text)">Pehchan · پہچان</b></div>
        {t("footer", L)}</div>''')


def ring(pct, color, caption):
    return f"""<div class="pc-ring" style="background: conic-gradient({color} {pct * 3.6}deg, rgba(255,255,255,0.07) 0deg);">
      <div class="inner"><div class="pct" style="color:{color}">{pct:.0f}%</div><div class="cap">{caption}</div></div></div>"""


def bar_row(label, value, color=None):
    style = f"background:{color}" if color else ""
    return f"""<div class="pc-row"><span>{label}</span><span><b style="color:var(--text)">{value * 100:.1f}%</b></span></div>
      <div class="pc-bar"><span style="width:{value * 100:.1f}%;{style}"></span></div>"""


def tips(keys):
    rows = "".join(f'<div class="pc-tip"><span class="b">✦</span><span>{t(k, L)}</span></div>' for k in keys)
    html(f'<div class="pc-text"><div class="pc-label">{t("tips", L)}</div>{rows}</div>')


def empty_state(art):
    html(f'<div class="pc-empty">{art}<div class="pc-text" style="text-align:center">{t("waiting", L)}</div></div>')


# =============================================================== HOME
def page_home():
    info = read_json(str(CURRENCY_INFO)) or {}
    acc = info.get("test_accuracy", 0) * 100

    st.write("")
    c1, c2 = st.columns([1.1, 1], vertical_alignment="center", gap="large")
    with c1:
        html(f"""<div class="pc-text">
          <span class="pc-badge"><span class="dot"></span>{t('badge', L)}</span>
          <div class="pc-hero-title">{t('hero_1', L)}<br><span class="grad">{t('hero_2', L)}</span></div>
          <div class="pc-hero-sub">{t('hero_sub', L)}</div>
          <div class="pc-stats">
            <div class="pc-stat"><div class="v">2</div><div class="l">{t('stat_models', L)}</div></div>
            <div class="pc-stat"><div class="v">{acc:.1f}%</div><div class="l">{t('stat_acc', L)}</div></div>
            <div class="pc-stat"><div class="v">EN · اردو</div><div class="l">{t('stat_lang', L)}</div></div>
          </div></div>""")
    with c2:
        html(D.hero_html())

    html(D.divider())
    html(f'<div class="pc-section" style="margin-top:14px"><h2>{t("choose", L)}</h2><p>{t("choose_sub", L)}</p></div>')
    a, b = st.columns(2, gap="large")
    with a:
        with st.container(key="card_ai"):
            html(f"""<div class="pc-card-art">{D.ai_card_svg()}</div>
              <div class="pc-text"><div class="pc-card-title">{t('ai_title', L)}</div>
              <div class="pc-card-desc">{t('ai_desc', L)}</div><span class="pc-tag">{t('ai_tag', L)}</span></div>""")
            st.button(t("open", L), key="open_ai", on_click=go, args=("ai",), icon=":material/arrow_forward:")
    with b:
        with st.container(key="card_note"):
            html(f"""<div class="pc-card-art">{D.note_card_svg()}</div>
              <div class="pc-text"><div class="pc-card-title">{t('note_title', L)}</div>
              <div class="pc-card-desc">{t('note_desc', L)}</div><span class="pc-tag">{t('note_tag', L)}</span></div>""")
            st.button(t("open", L), key="open_note", on_click=go, args=("note",), icon=":material/arrow_forward:")

    html(D.divider())
    html(f'<div class="pc-section" style="margin-top:14px"><h2>{t("how_title", L)}</h2></div>')
    steps = st.columns(3, gap="medium")
    for i, col in enumerate(steps, start=1):
        with col:
            html(f"""<div class="pc-step pc-text"><div class="art">{D.step_art(i)}</div><div class="num">0{i}</div>
                <h4>{t(f'step{i}_t', L)}</h4><p>{t(f'step{i}_d', L)}</p></div>""")

    st.write("")
    _, mid, _ = st.columns([1, 1, 1])
    with mid:
        st.button(t("results_link", L), key="home_results", on_click=go, args=("results",), width="stretch",
                  icon=":material/insights:")
    footer()


# =============================================================== AI vs REAL
def choose_sample(path):
    ss.ai_sample = path
    ss.nonce += 1  # clears the uploader / camera


def page_ai():
    home_button("top_ai")
    page_head(D.banner_ai, "kick_ai", t("ai_title", L), t("ai_page_sub", L))

    if not AI_MODEL.exists():
        st.warning(t("model_missing", L) + "  →  models/ai_detector.tflite")
        page_end()
        return

    left, right = st.columns([1.05, 1], gap="large")
    img = None
    with left:
        with st.container(key="panel_ai_in"):
            tab_up, tab_cam, tab_smp = st.tabs([t("tab_upload", L), t("tab_camera", L), t("tab_samples", L)])
            with tab_up:
                up = st.file_uploader(t("upload_label", L), type=["jpg", "jpeg", "png", "webp"], key=f"ai_up_{ss.nonce}")
            with tab_cam:
                cam = st.camera_input(t("camera_label", L), key=f"ai_cam_{ss.nonce}")
            with tab_smp:
                files = sorted(SAMPLES.glob("*.png")) if SAMPLES.exists() else []
                if files:
                    html(f'<div class="pc-text" style="color:var(--muted);font-size:.9rem">{t("samples_hint", L)}</div>')
                    cols = st.columns(6)
                    for i, f in enumerate(files):
                        with cols[i % 6]:
                            st.image(Image.open(f).resize((128, 128), Image.Resampling.LANCZOS), width="stretch")
                            label = t("sample_real", L) if f.stem.startswith("real") else t("sample_fake", L)
                            st.button(label, key=f"smp_{f.stem}", on_click=choose_sample, args=(str(f),),
                                      width="stretch")
            source = cam or up
            if source is not None:
                img = open_image(source)
            elif ss.ai_sample:
                img = open_image(ss.ai_sample)
            if img is not None:
                html(f'<div class="pc-label pc-text" style="margin-top:14px">{t("your_image", L)}</div>')
                preview = img if img.width >= 200 else img.resize((256, 256), Image.Resampling.LANCZOS)
                st.image(preview, width="stretch")
    with right:
        with st.container(key="panel_ai_out"):
            html(f'<div class="pc-label pc-text">{t("result", L)}</div>')
            if img is None:
                empty_state(D.empty_ai_svg())
            else:
                with st.spinner(t("analysing", L)):
                    p = predict_ai(img)
                if p >= AI_FAKE_AT:
                    color, verdict, expl = P_BAD, t("verdict_fake", L), t("expl_fake", L)
                elif p <= AI_REAL_AT:
                    color, verdict, expl = P_GOOD, t("verdict_real", L), t("expl_real", L)
                else:
                    color, verdict, expl = P_WARN, t("verdict_unsure", L), t("expl_unsure", L)
                html(f"""<div class="pc-verdict">{ring(p * 100, color, t('ai_meter', L))}
                    <div class="big" style="color:{color}">{verdict}</div>
                    <div class="ex pc-text" style="text-align:center">{expl}</div></div>""")
                html(bar_row(t("verdict_real", L), 1 - p, P_GOOD) + bar_row(t("verdict_fake", L), p, P_BAD))
                st.write("")
        st.write("")
        tips(["ai_tip_1", "ai_tip_2", "ai_tip_3"])
    page_end()


# =============================================================== RUPEE NOTE
def page_note():
    home_button("top_note")
    page_head(D.banner_note, "kick_note", t("note_title", L), t("note_page_sub", L))

    if not CURRENCY_MODEL.exists():
        st.warning(t("model_missing", L) + "  →  models/currency_model.tflite")
        page_end()
        return

    left, right = st.columns([1.05, 1], gap="large")
    img = None
    with left:
        with st.container(key="panel_note_in"):
            tab_up, tab_cam = st.tabs([t("tab_upload", L), t("tab_camera", L)])
            with tab_up:
                up = st.file_uploader(t("upload_label", L), type=["jpg", "jpeg", "png", "webp"], key="note_up")
            with tab_cam:
                cam = st.camera_input(t("camera_label", L), key="note_cam")
            source = cam or up
            if source is not None:
                img = open_image(source)
                html(f'<div class="pc-label pc-text" style="margin-top:14px">{t("your_image", L)}</div>')
                st.image(img, width="stretch")
        st.write("")
        chips = "".join(f'<span class="pc-chip" style="background:linear-gradient(135deg,{c1},{c2})">Rs {v:,}</span>'
                        for v, (c1, c2) in D.NOTE_COLORS.items())
        html(f'<div class="pc-label pc-text">{t("supported", L)}</div><div class="pc-chip-row">{chips}</div>')

    with right:
        with st.container(key="panel_note_out"):
            c1, c2 = st.columns([1, 1.2], vertical_alignment="center")
            with c1:
                html(f'<div class="pc-label pc-text">{t("result", L)}</div>')
            with c2:
                voice = st.segmented_control(t("speak_lang", L), ["English", "اردو"],
                                             default="اردو" if L == "ur" else "English", key="voice_ctrl",
                                             width="stretch", label_visibility="collapsed")
            vlang = "ur" if voice == "اردو" else "en"
            if img is None:
                empty_state(D.empty_note_svg())
            else:
                with st.spinner(t("analysing", L)):
                    classes, probs, sim = predict_note(img)
                k = int(np.argmax(probs))
                note, conf = classes[k], float(probs[k])
                is_pkr = sim >= read_json(str(CURRENCY_INFO))["openset"]["threshold"]
                recognised = is_pkr and conf >= NOTE_MIN_CONF
                if recognised:
                    g1, g2 = D.NOTE_COLORS[note]
                    html(f"""<div class="pc-note" style="background:linear-gradient(135deg,{g1},{g2})">
                        <div class="top"><span>PAKISTAN · RUPEES</span><span>✓ {conf * 100:.0f}%</span></div>
                        <div class="amt"><small>Rs.</small>{note:,}</div>
                        <div class="urdu">{SPOKEN['ur'][note]}</div></div>""")
                    spoken = SPOKEN[vlang][note]
                    html(f'<div class="pc-verdict"><div class="ex pc-text" style="text-align:center;margin-top:12px">'
                         f'{t("note_is", L)}: <b style="color:var(--text)">{SPOKEN[L][note]}</b></div></div>')
                else:
                    html(f"""<div class="pc-verdict"><div class="pc-warn-ico">?</div>
                        <div class="big" style="color:{P_WARN}">{t('verdict_unsure', L)}</div>
                        <div class="ex pc-text" style="text-align:center">{t('note_unsure' if is_pkr else 'note_not_pkr', L)}</div></div>""")
                    spoken = UNSURE_SPOKEN[vlang]
                try:
                    st.audio(speak(spoken, vlang), format="audio/mp3", autoplay=True)
                except Exception:
                    st.caption(t("voice_fail", L))

                if recognised:
                    order = np.argsort(probs)[::-1]
                    html(bar_row(t("confidence", L), conf))
                    st.write("")
                    html(f'<div class="pc-label pc-text" style="margin-top:10px">{t("other_guesses", L)}</div>')
                    html("".join(bar_row(f"Rs {classes[j]:,}", float(probs[j]), D.NOTE_COLORS[classes[j]][0])
                                 for j in order[1:3]))
        st.write("")
        tips(["note_tip_1", "note_tip_2", "note_tip_3"])
    page_end()


# =============================================================== RESULTS
def metric(value, label):
    return f'<div class="pc-metric pc-text"><div class="v">{value}</div><div class="l">{label}</div></div>'


def cm_table(cm, labels):
    cm = np.array(cm)
    peak = cm.max() or 1
    head = "<tr><th></th>" + "".join(f"<th>{l}</th>" for l in labels) + "</tr>"
    rows = ""
    for i, l in enumerate(labels):
        cells = ""
        for j in range(len(labels)):
            v = cm[i, j]
            a = 0.08 + 0.85 * v / peak
            base = D.P["primary"] if i == j else D.P["bad"]
            alpha = f"{int(a * 255):02x}" if v else "10"
            cells += f'<td style="background:{base}{alpha};color:{"#fff" if v else "var(--muted)"};font-weight:{700 if v else 400}">{v}</td>'
        rows += f"<tr><th>{l}</th>{cells}</tr>"
    return f'<table class="pc-cm">{head}{rows}</table>'


def page_results():
    home_button("top_res")
    page_head(D.banner_results, "kick_res", t("res_title", L), t("res_sub", L))

    info = read_json(str(CURRENCY_INFO))
    html(f'<div class="pc-section" style="margin-top:24px"><h2>{t("note_title", L)}</h2></div>')
    if info:
        cm = np.array(info["confusion_matrix"])
        per = cm.diagonal() / cm.sum(axis=1)
        c = st.columns(4)
        c[0].markdown(metric(f"{info['test_accuracy'] * 100:.1f}%", t("test_acc", L)), unsafe_allow_html=True)
        c[1].markdown(metric(f"{info['n_test']}", t("test_images", L)), unsafe_allow_html=True)
        c[2].markdown(metric(f"{len(info['classes'])}", t("classes", L)), unsafe_allow_html=True)
        c[3].markdown(metric(f"{info['openset']['foreign_rejected'] * 100:.1f}%", t("foreign_rej", L)),
                      unsafe_allow_html=True)
        st.write("")
        l, r = st.columns(2, gap="large")
        with l:
            with st.container(key="panel_res_bars"):
                html(f'<div class="pc-label pc-text">{t("per_class", L)}</div>')
                html("".join(bar_row(f"Rs {v:,}", float(p), D.NOTE_COLORS[v][0]) for v, p in zip(info["classes"], per)))
        with r:
            with st.container(key="panel_res_cm"):
                html(f'<div class="pc-label pc-text">{t("cm", L)}</div>')
                html(cm_table(cm, [f"{v}" for v in info["classes"]]))

    ai = read_json(str(AI_INFO))
    html(f'<div class="pc-section"><h2>{t("ai_title", L)}</h2></div>')
    if ai:
        c = st.columns(3)
        c[0].markdown(metric(f"{ai['test_accuracy'] * 100:.1f}%", t("test_acc", L)), unsafe_allow_html=True)
        c[1].markdown(metric(f"{ai['roc_auc']:.3f}", t("auc", L)), unsafe_allow_html=True)
        c[2].markdown(metric(f"{ai['n_test']:,}", t("test_images", L)), unsafe_allow_html=True)
        st.write("")
        l, r = st.columns(2, gap="large")
        with l:
            with st.container(key="panel_res_ai_cm"):
                html(f'<div class="pc-label pc-text">{t("cm", L)}</div>')
                html(cm_table(ai["confusion_matrix"], ["REAL", "AI"]))
        with r:
            curves = MODELS / "ai_training_curves.png"
            if curves.exists():
                with st.container(key="panel_res_ai_curves"):
                    st.image(str(curves), width="stretch")
    else:
        st.info(t("ai_not_trained", L))
    page_end()


# =============================================================== render
P_GOOD, P_BAD, P_WARN = D.P["good"], D.P["bad"], D.P["warn"]

top_bar()
{"home": page_home, "ai": page_ai, "note": page_note, "results": page_results}.get(ss.page, page_home)()
