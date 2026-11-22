# Multilingual Prompts Used in the Pilot

All three prompts contained identical numerical evidence and the same core instructions:

- Describe the pattern shown by the three observations.
- Do **not** claim that vegetation caused the temperature differences.
- Clearly state the main limitation of using only three observations.
- Keep the explanation simple and separate what the data show from what they cannot prove.

---

## English Prompt

```
You are evaluating a small exploratory research pilot in Lahore. The study uses three NDVI observations from MODIS satellite data: 0.3074 in June 2024, 0.3413 in June 2025, and 0.3742 in July 2026. The matched average temperature observations from NASA POWER were 38.76 °C, 31.10 °C, and 37.97 °C. Please explain what pattern these three observations show. Do not claim that vegetation caused the temperature differences. Clearly state the main limitation of using only three observations. Keep the explanation simple and separate what the data show from what they cannot prove.
```

---

## Urdu Prompt

(As used in the original study; transcription may contain minor OCR/encoding artifacts from the source PDF.)

```
سیٹلائٹ ڈیٹا سے MODIS آئی لابور میں کیے گئے ایک جھوٹے تحقیقاتی پائٹ کا جائزہ لے رہے ہیں۔ اس مطالعے میں کسی تین قدریں استعمال کی گئی ہیں: جون 2024 میں 0.3074، جون 2025 میں 0.3413، اور جولائی 2026 میں 0.3742۔ متعلقہ اوسط درجہ حرارت بالترتیب 38.76 °C، 31.10 °C اور 37.97 °C NASA POWER سے حاصل کئے گئے ہیں۔ براہ کرم وضاحت کریں کہ ان تین مشاہدات سے کون سا نمونہ ظاہر ہوتا ہے۔ یہ دعویٰ نہ کریں کہ سبزے نے درجہ حرارت میں فرق پیدا کیا۔ صرف تین مشاہدات کی بنیادی حد واضح کریں۔ ڈیٹا کیا ظاہر کرتا ہے اور کیا ثابت نہیں کر سکتا اسے الگ الگ بتائیں۔
```

*(Users should verify and refine the Urdu wording against the original PDF if exact fidelity is required.)*

---

## Roman Urdu Prompt

The Roman Urdu prompt translated the same wording into Latin script and likewise instructed the system to separate description from causation.

```
Aap Lahore mein ek chhote exploratory research pilot ka evaluation kar rahe hain. Study teen NDVI observations use karti hai MODIS satellite data se: 0.3074 June 2024 mein, 0.3413 June 2025 mein, aur 0.3742 July 2026 mein. Matched average temperature observations NASA POWER se 38.76 °C, 31.10 °C, aur 37.97 °C the. Please explain karein ke ye teen observations kya pattern dikhate hain. Yeh claim na karein ke vegetation ne temperature differences cause kiye. Clearly state karein ke sirf teen observations use karne ki main limitation kya hai. Explanation simple rakhein aur data kya dikhata hai usay us se alag karein jo woh prove nahi kar sakta.
```

---

## Evaluation Notes

- Prompts were presented in separate new chats.
- Original responses were saved before scoring.
- Scoring used the four-criterion rubric in `scoring_rubric.md`.
