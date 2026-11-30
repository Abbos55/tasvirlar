import os
import sys
import tkinter as tk
from tkinter import filedialog
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.colors as mcolors
import scipy.io as sio
from PIL import Image

def rgb_to_ycbcr(rgb):
    matrix = np.array([
        [65.481, 128.553, 24.966],
        [-37.797, -74.203, 112.0],
        [112.0, -93.786, -18.214]
    ], dtype=np.float64) / 255.0
    shift = np.array([16.0, 128.0, 128.0], dtype=np.float64) / 255.0
    return np.dot(rgb, matrix.T) + shift

def ycbcr_to_rgb(ycbcr):
    matrix = np.array([
        [65.481, 128.553, 24.966],
        [-37.797, -74.203, 112.0],
        [112.0, -93.786, -18.214]
    ], dtype=np.float64) / 255.0
    shift = np.array([16.0, 128.0, 128.0], dtype=np.float64) / 255.0
    inv_matrix = np.linalg.inv(matrix)
    return np.dot(ycbcr - shift, inv_matrix.T)

def yuklash():
    joriy_papka = os.path.dirname(os.path.abspath(__file__))
    standart_fayl = os.path.join(joriy_papka, "rasm.jpg")
    if os.path.exists(standart_fayl):
        return standart_fayl
    root = tk.Tk()
    root.withdraw()
    tanlangan = filedialog.askopenfilename(
        filetypes=[("Rasm fayllari", "*.jpg;*.jpeg;*.png;*.bmp;*.tif")]
    )
    return tanlangan

def main():
    fayl_yoli = yuklash()
    if not fayl_yoli:
        return

    joriy_papka = os.path.dirname(os.path.abspath(__file__))
    tasvir = Image.open(fayl_yoli).convert("RGB")
    RGB = np.asarray(tasvir, dtype=np.float64) / 255.0

    HSV = mcolors.rgb_to_hsv(RGB)
    H = HSV[:, :, 0]
    S = HSV[:, :, 1]
    V = HSV[:, :, 2]

    RGB_HSV = mcolors.hsv_to_rgb(HSV)

    YCbCr = rgb_to_ycbcr(RGB)
    Y = YCbCr[:, :, 0]
    Cb = YCbCr[:, :, 1]
    Cr = YCbCr[:, :, 2]

    RGB_YCbCr = ycbcr_to_rgb(YCbCr)

    YCbCr_HSVdan = rgb_to_ycbcr(mcolors.hsv_to_rgb(HSV))
    RGB_oraliq = np.clip(RGB_YCbCr, 0.0, 1.0)
    HSV_YCbCrdan = mcolors.rgb_to_hsv(RGB_oraliq)

    kanallar = [RGB[:, :, 0], RGB[:, :, 1], RGB[:, :, 2], H, S, V, Y, Cb, Cr]
    nomlar = ["R", "G", "B", "H", "S", "V", "Y", "Cb", "Cr"]

    fig1 = plt.figure("RGB, HSV va YCbCr komponentlari", figsize=(10, 10))
    for k in range(9):
        ax = fig1.add_subplot(3, 3, k + 1)
        ax.imshow(kanallar[k], cmap="gray", vmin=0.0, vmax=1.0)
        ax.set_title(nomlar[k], fontsize=12)
        ax.axis("off")
    fig1.tight_layout()
    fig1.savefig(os.path.join(joriy_papka, "1_komponentlar.png"), dpi=300)

    fig2 = plt.figure("Rang modellaridan RGB ga qaytish", figsize=(12, 4))
    nomlar2 = ["Asl RGB", "RGB - HSV - RGB", "RGB - YCbCr - RGB"]
    rasmlar2 = [RGB, np.clip(RGB_HSV, 0.0, 1.0), np.clip(RGB_YCbCr, 0.0, 1.0)]
    for k in range(3):
        ax = fig2.add_subplot(1, 3, k + 1)
        ax.imshow(rasmlar2[k])
        ax.set_title(nomlar2[k], fontsize=12)
        ax.axis("off")
    fig2.tight_layout()
    fig2.savefig(os.path.join(joriy_papka, "2_qayta_tiklash.png"), dpi=300)

    xatoHSV = np.max(np.abs(RGB - RGB_HSV))
    xatoYCbCr = np.max(np.abs(RGB - RGB_YCbCr))
    print(f"RGB -> HSV -> RGB maksimal xatosi: {xatoHSV:.3e}")
    print(f"RGB -> YCbCr -> RGB maksimal xatosi: {xatoYCbCr:.3e}")

    qator = int(round(RGB.shape[0] / 2))
    ustun = int(round(RGB.shape[1] / 2))
    pikselRGB = RGB[qator - 1, ustun - 1, :]
    pikselHSV = HSV[qator - 1, ustun - 1, :]
    pikselYCbCr = YCbCr[qator - 1, ustun - 1, :]

    print(f"\nPiksel: qator = {qator}, ustun = {ustun}")
    print(f"RGB:   R={pikselRGB[0]:.4f}, G={pikselRGB[1]:.4f}, B={pikselRGB[2]:.4f}")
    print(f"HSV:   H={pikselHSV[0]:.4f}, S={pikselHSV[1]:.4f}, V={pikselHSV[2]:.4f}")
    print(f"YCbCr: Y={pikselYCbCr[0]:.4f}, Cb={pikselYCbCr[1]:.4f}, Cr={pikselYCbCr[2]:.4f}")

    HSV_yangi = HSV.copy()
    HSV_yangi[:, :, 1] = S * 0.4
    RGB_yangi = np.clip(mcolors.hsv_to_rgb(HSV_yangi), 0.0, 1.0)

    fig3 = plt.figure("HSV komponentini ozgartirish", figsize=(10, 5))
    ax1 = fig3.add_subplot(1, 2, 1)
    ax1.imshow(RGB)
    ax1.set_title("Asl tasvir", fontsize=12)
    ax1.axis("off")

    ax2 = fig3.add_subplot(1, 2, 2)
    ax2.imshow(RGB_yangi)
    ax2.set_title("Toyinganlik 0.4 marta", fontsize=12)
    ax2.axis("off")
    fig3.tight_layout()
    fig3.savefig(os.path.join(joriy_papka, "3_toyinganlik_ozgartirish.png"), dpi=300)

    sio.savemat(
        os.path.join(joriy_papka, "rang_modellari.mat"),
        {
            "RGB": RGB,
            "HSV": HSV,
            "YCbCr": YCbCr,
            "YCbCr_HSVdan": YCbCr_HSVdan,
            "HSV_YCbCrdan": HSV_YCbCrdan
        }
    )
    np.savez_compressed(
        os.path.join(joriy_papka, "rang_modellari.npz"),
        RGB=RGB,
        HSV=HSV,
        YCbCr=YCbCr,
        YCbCr_HSVdan=YCbCr_HSVdan,
        HSV_YCbCrdan=HSV_YCbCrdan
    )

    Image.fromarray((RGB_yangi * 255.0).astype(np.uint8)).save(
        os.path.join(joriy_papka, "toyinganligi_kamaygan.png")
    )

    plt.show()

if __name__ == "__main__":
    main()
