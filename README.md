# Prediksi Penjualan Global Game PS4 (Regresi Linear Berganda)

UTS Pembelajaran Mesin. Target: `Global`; fitur: `North America`, `Europe`, `Japan` (juta kopi).
Dataset: PS4_GamesSales.csv (1034 game).

## Struktur
- `notebook/PS4_Regresi_Linear_Berganda.ipynb` : EDA sampai simpan model (jalankan di Google Colab)
- `model/model.joblib`, `model/metrics.json` : hasil notebook
- `api/index.py`, `templates/index.html` : aplikasi Flask + Bootstrap
- `vercel.json`, `requirements.txt` : konfigurasi deploy

## Jalankan lokal
```
pip install -r requirements.txt
python api/index.py
```

## Deploy
1. Push folder ini ke repo GitHub.
2. Vercel: Add New Project, import repo, Deploy (tanpa pengaturan tambahan).

## Jika model dilatih ulang di Colab
Ganti `model/model.joblib` dan `model/metrics.json`, lalu samakan baris `scikit-learn==...` di
`requirements.txt` dengan versi yang dicetak notebook (pickle sensitif terhadap versi).
