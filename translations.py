"""All app text in English and Urdu. To change any wording, edit it here."""

T = {
    # ---------- general ----------
    "app_name": {"en": "Pehchan", "ur": "پہچان"},
    "app_sub": {"en": "Identity & Recognition", "ur": "شناخت اور پہچان"},
    "kick_ai": {"en": "Tool 01 · Image check", "ur": "ٹول ۰۱ · تصویر کی جانچ"},
    "kick_note": {"en": "Tool 02 · Accessibility", "ur": "ٹول ۰۲ · رسائی"},
    "kick_res": {"en": "Under the hood", "ur": "اندر کی کہانی"},
    "home": {"en": "Back to Home", "ur": "ہوم پیج پر واپس"},
    "lang_label": {"en": "Language", "ur": "زبان"},
    "footer": {
        "en": "Deep Learning Lab Project · COMSATS University Islamabad · Made by Umamah",
        "ur": "ڈیپ لرننگ لیب پروجیکٹ · کامسیٹس یونیورسٹی اسلام آباد · تیار کردہ: اُمامہ",
    },
    # ---------- home ----------
    "badge": {"en": "Powered by Deep Learning", "ur": "ڈیپ لرننگ کی طاقت سے"},
    "hero_1": {"en": "See the truth.", "ur": "سچ کو پہچانیں۔"},
    "hero_2": {"en": "Know your money.", "ur": "اپنی کرنسی جانیں۔"},
    "hero_sub": {
        "en": "Two smart tools in one app: spot images made by AI, and let the app read Pakistani rupee notes out loud for people who cannot see them.",
        "ur": "ایک ایپ میں دو سمارٹ ٹولز: اے آئی سے بنی تصاویر کو پہچانیں، اور پاکستانی کرنسی نوٹ کو بلند آواز میں سنیں — اُن لوگوں کے لیے جو دیکھ نہیں سکتے۔",
    },
    "stat_models": {"en": "Deep learning models", "ur": "ڈیپ لرننگ ماڈلز"},
    "stat_acc": {"en": "Rupee model accuracy", "ur": "نوٹ ماڈل کی درستگی"},
    "stat_lang": {"en": "Languages + voice", "ur": "زبانیں + آواز"},
    "choose": {"en": "Choose a tool", "ur": "ایک ٹول منتخب کریں"},
    "choose_sub": {"en": "Tap a card to get started", "ur": "شروع کرنے کے لیے کسی کارڈ پر کلک کریں"},
    "ai_title": {"en": "Real or AI?", "ur": "اصلی یا اے آئی؟"},
    "ai_desc": {
        "en": "Upload any picture and find out if it is a real photo or an image created by AI.",
        "ur": "کوئی بھی تصویر اپ لوڈ کریں اور جانیں کہ یہ اصلی تصویر ہے یا اے آئی سے بنائی گئی ہے۔",
    },
    "ai_tag": {"en": "Fights fake images", "ur": "جعلی تصاویر کے خلاف"},
    "note_title": {"en": "Rupee Note Reader", "ur": "کرنسی نوٹ ریڈر"},
    "note_desc": {
        "en": "Show a Pakistani rupee note. The app tells you its value and speaks it out loud.",
        "ur": "پاکستانی نوٹ دکھائیں۔ ایپ اس کی مالیت بتائے گی اور بول کر سنائے گی۔",
    },
    "note_tag": {"en": "Helps blind & low-vision users", "ur": "نابینا افراد کی مدد کے لیے"},
    "open": {"en": "Open tool", "ur": "ٹول کھولیں"},
    "how_title": {"en": "How it works", "ur": "یہ کیسے کام کرتا ہے"},
    "step1_t": {"en": "Add a picture", "ur": "تصویر شامل کریں"},
    "step1_d": {"en": "Upload a photo or use your camera.", "ur": "تصویر اپ لوڈ کریں یا کیمرہ استعمال کریں۔"},
    "step2_t": {"en": "Neural network thinks", "ur": "نیورل نیٹ ورک سوچتا ہے"},
    "step2_d": {"en": "A trained CNN looks for patterns in the pixels.", "ur": "تربیت یافتہ سی این این تصویر کے پکسلز میں پیٹرن تلاش کرتا ہے۔"},
    "step3_t": {"en": "Get your answer", "ur": "جواب حاصل کریں"},
    "step3_d": {"en": "See the result with a confidence score — and hear it.", "ur": "نتیجہ اعتماد کے اسکور کے ساتھ دیکھیں — اور سنیں۔"},
    "results_link": {"en": "See model results", "ur": "ماڈل کے نتائج دیکھیں"},
    # ---------- shared tool page ----------
    "tab_upload": {"en": ":material/upload: Upload", "ur": ":material/upload: اپ لوڈ"},
    "tab_camera": {"en": ":material/photo_camera: Camera", "ur": ":material/photo_camera: کیمرہ"},
    "tab_samples": {"en": ":material/photo_library: Samples", "ur": ":material/photo_library: نمونے"},
    "upload_label": {"en": "Choose an image (JPG / PNG)", "ur": "تصویر منتخب کریں (JPG / PNG)"},
    "camera_label": {"en": "Take a photo", "ur": "تصویر کھینچیں"},
    "your_image": {"en": "Your image", "ur": "آپ کی تصویر"},
    "result": {"en": "Result", "ur": "نتیجہ"},
    "waiting": {"en": "Add an image on the left to see the result here.", "ur": "نتیجہ دیکھنے کے لیے تصویر شامل کریں۔"},
    "analysing": {"en": "The neural network is analysing…", "ur": "نیورل نیٹ ورک تجزیہ کر رہا ہے…"},
    "confidence": {"en": "Confidence", "ur": "اعتماد"},
    "tips": {"en": "Tips for best results", "ur": "بہترین نتائج کے لیے مشورے"},
    "model_missing": {
        "en": "Model file not found. Please add it to the models folder (see README).",
        "ur": "ماڈل فائل نہیں ملی۔ براہ کرم اسے models فولڈر میں شامل کریں (README دیکھیں)۔",
    },
    "use_sample": {"en": "Use this", "ur": "یہ استعمال کریں"},
    # ---------- AI page ----------
    "ai_page_sub": {
        "en": "Transfer learning: EfficientNetB0 fine-tuned on real photos vs images from Midjourney, DALL·E, Stable Diffusion and Nano Banana Pro.",
        "ur": "ٹرانسفر لرننگ: ایفیشنٹ نیٹ بی زیرو کو اصلی تصاویر اور مڈجرنی، ڈال-ای، اسٹیبل ڈفیوژن اور نینو بنانا پرو کی تصاویر پر تربیت دی گئی۔",
    },
    "verdict_real": {"en": "Real photo", "ur": "اصلی تصویر"},
    "verdict_fake": {"en": "AI-generated", "ur": "اے آئی سے بنی ہوئی"},
    "verdict_unsure": {"en": "Not sure", "ur": "یقین نہیں"},
    "expl_real": {
        "en": "The patterns in this image look like a real camera photo.",
        "ur": "اس تصویر کے پیٹرن اصلی کیمرے کی تصویر جیسے ہیں۔",
    },
    "expl_fake": {
        "en": "The model found pixel patterns that AI image generators usually leave behind.",
        "ur": "ماڈل کو ایسے پیٹرن ملے جو عام طور پر اے آئی سے بنی تصاویر میں ہوتے ہیں۔",
    },
    "expl_unsure": {
        "en": "The signals are mixed, so the model will not guess. Try another image.",
        "ur": "اشارے ملے جلے ہیں، اس لیے ماڈل اندازہ نہیں لگائے گا۔ کوئی اور تصویر آزمائیں۔",
    },
    "ai_meter": {"en": "Chance it is AI-made", "ur": "اے آئی سے بننے کا امکان"},
    "ai_tip_1": {"en": "Use the original image file — screenshots and heavy editing make it harder.", "ur": "اصل تصویر استعمال کریں — اسکرین شاٹ اور زیادہ ایڈیٹنگ سے مشکل ہوتی ہے۔"},
    "ai_tip_2": {"en": "Every image is resized to 224×224 pixels before the network sees it.", "ur": "نیٹ ورک کو دکھانے سے پہلے ہر تصویر 224×224 پکسلز کی کر دی جاتی ہے۔"},
    "ai_tip_3": {"en": "Brand-new AI generators can sometimes fool it.", "ur": "بالکل نئے اے آئی جنریٹرز کبھی کبھار اسے دھوکہ دے سکتے ہیں۔"},
    "samples_hint": {"en": "Test images the model has never seen:", "ur": "وہ ٹیسٹ تصاویر جو ماڈل نے پہلے کبھی نہیں دیکھیں:"},
    "sample_real": {"en": "Real", "ur": "اصلی"},
    "sample_fake": {"en": "AI", "ur": "اے آئی"},
    # ---------- Note page ----------
    "note_page_sub": {
        "en": "MobileNetV2 deep features + a neural classifier, trained on Pakistani banknotes.",
        "ur": "موبائل نیٹ وی ٹو کے ڈیپ فیچرز اور نیورل کلاسیفائر، پاکستانی نوٹوں پر تربیت یافتہ۔",
    },
    "note_is": {"en": "This note is", "ur": "یہ نوٹ ہے"},
    "rupees": {"en": "Rupees", "ur": "روپے"},
    "speak_lang": {"en": "Voice language", "ur": "آواز کی زبان"},
    "hear_again": {"en": "🔊  Listen", "ur": "🔊  سنیں"},
    "voice_fail": {"en": "Voice needs internet. Showing text only.", "ur": "آواز کے لیے انٹرنیٹ ضروری ہے۔ صرف تحریر دکھائی جا رہی ہے۔"},
    "note_unsure": {
        "en": "I could not recognise this note clearly. Please take a closer, brighter photo of one note.",
        "ur": "میں اس نوٹ کو واضح طور پر نہیں پہچان سکا۔ براہ کرم ایک نوٹ کی قریب سے اور روشنی میں تصویر لیں۔",
    },
    "note_not_pkr": {
        "en": "This does not look like a Pakistani rupee note. Please show one PKR note clearly.",
        "ur": "یہ پاکستانی روپے کا نوٹ نہیں لگتا۔ براہ کرم ایک پاکستانی نوٹ واضح طور پر دکھائیں۔",
    },
    "note_tip_1": {"en": "One note at a time, filling most of the photo.", "ur": "ایک وقت میں ایک نوٹ، جو تصویر کا زیادہ حصہ بھرے۔"},
    "note_tip_2": {"en": "Good light, no strong shadows or glare.", "ur": "اچھی روشنی، گہرے سائے یا چمک کے بغیر۔"},
    "note_tip_3": {"en": "Front or back side both work.", "ur": "نوٹ کا اگلا یا پچھلا دونوں رخ چلتے ہیں۔"},
    "supported": {"en": "Supported notes", "ur": "معاون نوٹ"},
    "other_guesses": {"en": "Other possibilities", "ur": "دیگر امکانات"},
    # ---------- results page ----------
    "res_title": {"en": "Model Results", "ur": "ماڈل کے نتائج"},
    "res_sub": {"en": "How well the two neural networks perform on test data they never saw during training.", "ur": "دونوں نیورل نیٹ ورکس اُس ٹیسٹ ڈیٹا پر کیسی کارکردگی دکھاتے ہیں جو تربیت میں شامل نہیں تھا۔"},
    "test_acc": {"en": "Test accuracy", "ur": "ٹیسٹ درستگی"},
    "test_images": {"en": "Test samples", "ur": "ٹیسٹ نمونے"},
    "classes": {"en": "Classes", "ur": "کلاسز"},
    "per_class": {"en": "Accuracy per note", "ur": "ہر نوٹ کی درستگی"},
    "cm": {"en": "Confusion matrix (rows = true, columns = predicted)", "ur": "کنفیوژن میٹرکس (قطاریں = اصل، کالم = پیشگوئی)"},
    "foreign_rej": {"en": "Foreign notes correctly rejected", "ur": "غیر ملکی نوٹ درست طور پر مسترد"},
    "auc": {"en": "ROC-AUC", "ur": "آر او سی - اے یو سی"},
    "ai_not_trained": {"en": "Train the AI detector in Colab to see its results here.", "ur": "نتائج دیکھنے کے لیے کولیب میں اے آئی ڈیٹیکٹر کو تربیت دیں۔"},
}

# Spoken words for each note
SPOKEN = {
    "en": {10: "Ten rupees", 20: "Twenty rupees", 50: "Fifty rupees", 100: "One hundred rupees",
           500: "Five hundred rupees", 1000: "One thousand rupees", 5000: "Five thousand rupees"},
    "ur": {10: "دس روپے", 20: "بیس روپے", 50: "پچاس روپے", 100: "سو روپے",
           500: "پانچ سو روپے", 1000: "ایک ہزار روپے", 5000: "پانچ ہزار روپے"},
}
UNSURE_SPOKEN = {"en": "Sorry, I could not recognise this note. Please try again.",
                 "ur": "معاف کیجیے، میں یہ نوٹ نہیں پہچان سکا۔ دوبارہ کوشش کریں۔"}


def t(key, lang):
    return T[key][lang]
