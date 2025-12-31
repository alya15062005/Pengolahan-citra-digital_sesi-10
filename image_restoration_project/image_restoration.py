# Import library untuk membaca gambar
import imageio.v2 as imageio

# Import numpy untuk operasi array dan matriks
import numpy as np

# Import matplotlib untuk menampilkan gambar
import matplotlib.pyplot as plt



# 1. MEMBACA CITRA ASLI

# Membaca file gambar dari folder yang sama
image = imageio.imread('image_asli.jpg')

# Mengecek apakah gambar RGB (3 channel)
# Jika iya, ubah menjadi grayscale
if len(image.shape) == 3:
    # Mengubah RGB ke grayscale dengan rata-rata channel
    image = np.mean(image, axis=2)



# 2. MENAMBAHKAN NOISE (KERUSAKAN CITRA)

# Membuat noise Gaussian dengan mean 0 dan std deviasi 25
noise = np.random.normal(0, 25, image.shape)

# Menambahkan noise ke citra asli
noisy_image = image + noise

# Membatasi nilai pixel agar tetap antara 0 - 255
noisy_image = np.clip(noisy_image, 0, 255)



# 3. IMAGE RESTORATION (MEAN FILTER)

# Menentukan ukuran kernel (3x3)
kernel_size = 3

# Menentukan padding (setengah dari kernel)
pad = kernel_size // 2

# Menambahkan padding pada citra noisy
padded_image = np.pad(noisy_image, pad, mode='edge')

# Membuat array kosong untuk citra hasil restorasi
restored_image = np.zeros_like(noisy_image)

# Proses filtering pixel per pixel
for i in range(noisy_image.shape[0]):
    for j in range(noisy_image.shape[1]):

        # Mengambil area 3x3 di sekitar pixel
        region = padded_image[i:i+kernel_size, j:j+kernel_size]

        # Menghitung nilai rata-rata area tersebut
        restored_image[i, j] = np.mean(region)


# 4. MENAMPILKAN HASIL

# Mengatur ukuran tampilan
plt.figure(figsize=(12, 4))

# Menampilkan citra asli
plt.subplot(1, 3, 1)
plt.title("Citra Asli")
plt.imshow(image, cmap='gray')
plt.axis('off')

# Menampilkan citra yang sudah diberi noise
plt.subplot(1, 3, 2)
plt.title("Citra Ber-noise")
plt.imshow(noisy_image, cmap='gray')
plt.axis('off')

# Menampilkan citra hasil restorasi
plt.subplot(1, 3, 3)
plt.title("Hasil Image Restoration")
plt.imshow(restored_image, cmap='gray')
plt.axis('off')

# Menampilkan semua gambar
plt.show()