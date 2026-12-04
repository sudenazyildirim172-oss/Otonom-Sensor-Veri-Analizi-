import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import numpy as np


class SensorAnalizci:
    def __init__(self, dosya_yolu):
        self.dosya_yolu = dosya_yolu
        self.veri = pd.read_csv(dosya_yolu)

    def ortalama_hesapla(self):
        hizlar = self.veri["hiz_kmh"].to_numpy()
        mesafeler = self.veri["engel_mesafesi_m"].to_numpy()

        ortalama_hiz = np.mean(hizlar)
        ortalama_mesafe = np.mean(mesafeler)
        return ortalama_hiz, ortalama_mesafe

    def en_yakin_engel_bul(self):
        mesafeler = self.veri["engel_mesafesi_m"].to_numpy()
        en_yakin = np.min(mesafeler)
        return en_yakin


def guvenlik_durumu_belirle(en_yakin_mesafe):
    if en_yakin_mesafe < 5.0:
        return "KRİTİK UYARI: Engel çok yakın! Acil frenleme devreye alındı.", "#d93025"
    else:
        return "GÜVENLİ SÜRÜŞ: Engel mesafesi normal seviyede.", "#188038"


class ArayuzUygulamasi:
    def __init__(self, pencere):
        self.pencere = pencere
        self.pencere.title("Otonom Araç Sensör Veri Analizi")
        self.pencere.geometry("460x360")
        self.pencere.configure(bg="#1e1e2e")

        # Başlık
        tk.Label(
            pencere,
            text="Otonom Araç Sensör Analizi",
            font=("Segoe UI", 15, "bold"),
            bg="#1e1e2e",
            fg="#cdd6f4",
        ).pack(pady=(20, 5))

        self.dosya_etiketi = tk.Label(
            pencere,
            text="Aktif Dosya: sensor_verileri.csv",
            font=("Segoe UI", 9),
            bg="#1e1e2e",
            fg="#a6adc8",
        )
        self.dosya_etiketi.pack(pady=(0, 15))

        # Butonlar
        buton_cercevesi = tk.Frame(pencere, bg="#1e1e2e")
        buton_cercevesi.pack(pady=5)

        tk.Button(
            buton_cercevesi,
            text="Varsayılan Veriyi Analiz Et",
            command=lambda: self.analiz_et("sensor_verileri.csv"),
            font=("Segoe UI", 10, "bold"),
            bg="#89b4fa",
            fg="#11111b",
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2",
        ).pack(side="left", padx=5)

        tk.Button(
            buton_cercevesi,
            text="Farklı CSV Seç",
            command=self.dosya_sec,
            font=("Segoe UI", 10),
            bg="#313244",
            fg="#cdd6f4",
            relief="flat",
            padx=12,
            pady=6,
            cursor="hand2",
        ).pack(side="left", padx=5)

        # Sonuç Kartı
        self.sonuc_cercevesi = tk.Frame(pencere, bg="#313244", padx=20, pady=15)
        self.sonuc_cercevesi.pack(fill="x", padx=30, pady=20)

        self.hiz_etiketi = tk.Label(
            self.sonuc_cercevesi,
            text="Ortalama Hız: -",
            font=("Segoe UI", 11),
            bg="#313244",
            fg="#cdd6f4",
            anchor="w",
        )
        self.hiz_etiketi.pack(fill="x", pady=3)

        self.ort_mesafe_etiketi = tk.Label(
            self.sonuc_cercevesi,
            text="Ortalama Engel Mesafesi: -",
            font=("Segoe UI", 11),
            bg="#313244",
            fg="#cdd6f4",
            anchor="w",
        )
        self.ort_mesafe_etiketi.pack(fill="x", pady=3)

        self.en_yakin_etiketi = tk.Label(
            self.sonuc_cercevesi,
            text="En Yakın Engel Mesafesi: -",
            font=("Segoe UI", 11, "bold"),
            bg="#313244",
            fg="#f9e2af",
            anchor="w",
        )
        self.en_yakin_etiketi.pack(fill="x", pady=3)

        self.durum_etiketi = tk.Label(
            pencere,
            text="Analiz başlatılmadı.",
            font=("Segoe UI", 10, "bold"),
            bg="#1e1e2e",
            fg="#a6adc8",
            wraplength=400,
        )
        self.durum_etiketi.pack(pady=5)

        # Açılışta varsayılan dosyayı otomatik analiz et
        self.analiz_et("sensor_verileri.csv")

    def dosya_sec(self):
        yol = filedialog.askopenfilename(
            title="Sensör CSV Dosyası Seçin",
            filetypes=[("CSV Dosyaları", "*.csv")],
        )
        if yol:
            self.analiz_et(yol)

    def analiz_et(self, dosya_yolu):
        try:
            analizci = SensorAnalizci(dosya_yolu)
            ort_hiz, ort_mesafe = analizci.ortalama_hesapla()
            en_yakin = analizci.en_yakin_engel_bul()
            durum_metni, renk = guvenlik_durumu_belirle(en_yakin)

            dosya_adi = dosya_yolu.split("/")[-1].split("\\")[-1]
            self.dosya_etiketi.config(text=f"Aktif Dosya: {dosya_adi}")
            self.hiz_etiketi.config(text=f"Ortalama Hız: {ort_hiz:.2f} km/s")
            self.ort_mesafe_etiketi.config(
                text=f"Ortalama Engel Mesafesi: {ort_mesafe:.2f} m"
            )
            self.en_yakin_etiketi.config(
                text=f"En Yakın Engel Mesafesi: {en_yakin:.2f} m"
            )
            self.durum_etiketi.config(text=durum_metni, fg=renk)

        except Exception as hata:
            messagebox.showerror("Hata", f"Dosya okunurken sorun oluştu:\n{hata}")


if __name__ == "__main__":
    ana_pencere = tk.Tk()
    uygulama = ArayuzUygulamasi(ana_pencere)
    ana_pencere.mainloop()