import requests

print("Menyambungkan ke Server Open-Meteo (Tanpa API Key!)...")

# Koordinat pusat Jakarta
latitude = -6.2000
longitude = 106.8166

# URL ini SUDAH merupakan pemanggilan API-nya. Tidak perlu kunci apa pun.
url = f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,relative_humidity_2m,precipitation,weather_code&timezone=Asia%2FJakarta"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    current = data['current']
    
    suhu = current['temperature_2m']
    kelembapan = current['relative_humidity_2m']
    hujan_mm = current['precipitation']
    
    print("✅ BERHASIL! Ini datanya:")
    print(f"Suhu: {suhu} °C | Kelembapan: {kelembapan}% | Hujan: {hujan_mm} mm")
else:
    print(f"❌ GAGAL. Error Code: {response.status_code}")