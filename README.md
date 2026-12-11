# 🔤 Tipografi Bülteni — Arşiv ve Arama Motoru

[![GitHub Pages](https://img.shields.io/badge/Canlı%20Site-GitHub%20Pages-success?style=flat&logo=github)](https://tipografitoplulugu.github.io/bulten-arsivi/)

[Türkçe Tipografi Topluluğu](https://tipografi.substack.com) tarafından 2019 yılından bu yana düzenli olarak yayımlanan aylık bültenlerin tam metin aranabilir dijital arşivi ve bilgi tabanı.

👉 **Canlı Arama Motoru:** [tipografitoplulugu.github.io/bulten-arsivi](https://tipografitoplulugu.github.io/bulten-arsivi/)

---

## Proje Hakkında

Bu proje; tipografi, yazı tasarımı, görsel kimlik, açık kaynaklı fontlar, lisanslama tartışmaları, kaligrafi ve baskı tarihi üzerine dünyadan ve Türkiye’den derlenen aylık gelişmelerin toplandığı kapsamlı bir arama platformudur.

Arşivde yer alan bültenler, bağımsız haber bloklarına ayrılarak tam metin arama (Full-Text Search) motoruyla indekslenmiştir.

---

## Özellikler

* **Hızlı Tam Metin Arama:** Aradığınız terimi (*örn: değişken yazıtipi, Monotype, Gutenberg, kaligrafi, yapay zekâ*) başlık ve paragraflar içinde istemci tarafında anlık olarak bulur.
* **Akıllı Sonuç Kartları:** Aranan anahtar kelimenin hangi aylarda ve hangi bültenlerde yer aldığını özet kaynak bilgisiyle gösterir.
* **Yıl Bazlı Filtreleme:** 2019–2026 arasındaki belirli bir yıla odaklanarak arama yapabilme imkânı.
* **Saf Statik Mimari:** Canlı site (`index.html`, `app.js`, `style.css`) GitHub Pages üzerinde harici sunucu veya dış Python bağımlılığı olmadan çalışır. Arşiv kaynak verisi `tipografi_arsivi.db` (SQLite) ve `bulten_urls.json` dosyalarında tutulur; dağıtım sırasında `export_data.py` ile statik `arsiv.json` çıktısına dönüştürülür.
* **İngilizce Çeviri:** Bültenlerin İngilizce çevirileri (`en/`, `arsiv-en.json`, `issues-en.json`).

---

## Topluluk & Bağlantılar

E-posta: tipografitoplulugu@gmail.com

Tipografi Bülteni: [tipografi.substack.com](https://tipografi.substack.com/)

X: [@tipografi](https://x.com/tipografi)

Instagram: [@tipografitoplulugu](https://www.instagram.com/tipografitoplulugu)

YouTube: [@tipografi](https://www.youtube.com/@tipografi)

---

## Lisans

Tipografi Bülteni'nin özgün metinleri ve İngilizce çevirileri [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.tr) ile lisanslanmıştır; görseller, diğer üçüncü taraf unsurları ve sitenin kaynak kodu kapsam dışıdır. Ayrıntılar için [LICENSE.md](LICENSE.md) dosyasına bakın.
