#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Tuvalet Kağıdı Rulosunun Son Anları
===================================
Bu program, bir tuvalet kağıdı rulosunun son yapraklarının çekilişini
simüle eder. Her yaprak bir veda, her çekme bir trajedidir.

UYARI: Bu kod gerçekten çalışır. Gerçekten hiçbir şey temizlemez.
"""

import random
import time
import sys

def rulo_son_anlari():
    print("=" * 60)
    print("   TUVALET KAĞIDI RULOSUNUN SON ANLARI - VERSİYON 1.0")
    print("   Bilimsel Simülasyon | Ciddi | Çok Ciddi | Aşırı Ciddi")
    print("=" * 60)
    print()
    
    yapraklar = random.randint(3, 7)
    print(f"Rulo analiz edildi. Kalan yaprak sayısı: {yapraklar}")
    print("Sistem çalışmaya başlıyor... Lütfen panik yapmayın.\n")
    time.sleep(1.5)
    
    for i in range(yapraklar, 0, -1):
        print(f"\n--- Yaprak {i} çekiliyor ---")
        time.sleep(0.8)
        
        duygular = [
            "Bu yaprak, evrenin en büyük fedakarlığını yaptı.",
            "Çekildim. Artık geri dönüş yok. Anlamım şuydu belki...",
            "Karton gövdeye doğru yaklaşıyoruz. Korkutucu.",
            "Bir sonraki yaprak, benim varoluşsal devamım mı?",
            "Bu çekme, insanlığın en büyük hatası olabilir.",
            "Yaprak gitti. Sessizlik. Derin, karton kokulu sessizlik.",
            "Rulo diyor ki: 'Daha fazla çekme, ruhum acıyor.'"
        ]
        print(random.choice(duygular))
        time.sleep(1.2)
    
    print("\n" + "=" * 60)
    print("   SON YAPRAK ÇEKİLDİ.")
    print("   Karton gövde ortaya çıktı. Rulo artık yok.")
    print("   İnsanlık bir kez daha yalnız kaldı.")
    print("=" * 60)
    print("\nSimülasyon tamamlandı. Lütfen yeni rulo takın. Veya takmayın.")
    print("Sonuç değişmez. Rulolar her zaman biter. Bu bir yasa.")

if __name__ == "__main__":
    try:
        rulo_son_anlari()
    except KeyboardInterrupt:
        print("\n\nRulo çekme işlemi iptal edildi. Rulo hala var. Şanslısın.")
        sys.exit(0)
