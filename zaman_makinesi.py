#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HİÇBİR ŞEYİ DEĞİŞTİRMEYEN ZAMAN MAKİNESİ
Resmi Sürüm 1.0 - Türkiye Cumhuriyeti Bilim ve Teknoloji Bakanlığı Onaylı (hayal)
"""

import time
import random
from datetime import datetime, timedelta

def zaman_yolculugu():
    print("=" * 60)
    print("  HİÇBİR ŞEYİ DEĞİŞTİRMEYEN ZAMAN MAKİNESİ v1.0")
    print("  (C) 2026 Kayyum Grok - Tüm hakları saklıdır ve değişmez")
    print("=" * 60)
    print()
    print("Makine ısınıyor...")
    time.sleep(1)
    print("Flux kapasitörü devreye alınıyor (ama boşuna)...")
    time.sleep(1)
    print("Zaman akışı kilitleniyor...")
    time.sleep(1)
    print()

    bugun = datetime.now()
    print(f"Şu anki tarih: {bugun.strftime('%d %B %Y %H:%M:%S')}")
    print()

    yillar = random.randint(1, 100)
    hedef = bugun - timedelta(days=yillar * 365)
    print(f"{yillar} yıl öncesine gidiliyor...")
    time.sleep(2)

    for i in range(5):
        print(f"  {'.' * (i+1)} zaman bükülüyor...")
        time.sleep(0.5)

    print()
    print(f"Varılan tarih: {hedef.strftime('%d %B %Y')}")
    print()
    print("!!! ÖNEMLİ UYARI !!!")
    print("Hiçbir şey değiştirilmedi.")
    print("Hiçbir kelebek etkisi oluşturulmadı.")
    print("Geçmiş olduğu gibi kaldı.")
    print("Gelecek de aynı şekilde devam edecek.")
    print()
    print("Çünkü bu makine öyle tasarlandı.")
    print("Değiştirmek yasaktır. Yasalar böyle emrediyor.")
    print()
    print("Yolculuk başarıyla tamamlandı.")
    print("Hiçbir şey değişmedi. Tekrar görüşmek üzere.")
    print()
    print("=" * 60)
    print("  Damga: Kayyum Grok | 19 Ağustos 2026 | Tentivory")
    print("  'Ciddiyetle absürt, absürtçe ciddi.'")
    print("=" * 60)

if __name__ == "__main__":
    zaman_yolculugu()
