# 1. Load the module

import logging
import sys 


# 2. Melakukan Konfigurasi logging
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler("app.log")
    ]
)   

# 3. Membuat data dummy untuk semua jenis layer

data_layer = [
    {"layer": "Jalan A", "feature": 1200},
    {"layer": "Sungai B", "feature": 560},
    {"layer": "Bangunan C", "feature": 0},
    {"layer": "Jalan D", "feature": 1200},
    {"layer": "Sungai E", "feature": 560},
    {"layer": "Bangunan F", "feature": 0},
    {"layer": "Jalan G", "feature": 1200},
    {"layer": "Sungai H", "feature": 560},
    {"layer": "Bangunan I", "feature": 0},
    {"layer": "Jalan J", "feature": 1200},
    {"layer": "Sungai K", "feature": 560},
    {"layer": "Bangunan L", "feature": 0},
    {"layer": "Jalan M", "feature": 1200},
    {"layer": "Sungai N", "feature": 560},
    {"layer": "Bangunan O", "feature": 0},
    {"layer": "Jalan P", "feature": 1200},
    {"layer": "Sungai Q", "feature": 560},
    {"layer": "Bangunan R", "feature": 0},
    {"layer": "Jalan S", "feature": 1200},
    {"layer": "Sungai T", "feature": 560},
    {"layer": "Bangunan U", "feature": 0},
    {"layer": "Jalan V", "feature": 1200},
    {"layer": "Sungai W", "feature": 560},
    {"layer": "Bangunan X", "feature": 0},

]

# 4. Memulai Logging Info

logging.info("===== Memulai Pipeline Untuk mengecek CRS ====")

# 5. Melakukan pengecekan data fitur shapefile (melakukan fitur Looping dan iterasi)
for layer in data_layer:
    feature = layer.get("feature")
    try:
        if feature > 0:
            logging.info(f"Layer {layer} memiliki {feature} fitur.")
        else:
            logging.warning(f"Layer {layer} tidak memiliki fitur.")

    except Exception as e:
        logging.error(f"Terjadi kesalahan saat memeriksa layer {layer}: {str(e)}")

print("===== Pipeline Selesai =====")
