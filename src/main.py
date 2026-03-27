import os
import requests
from dotenv import load_dotenv


load_dotenv()

API_KEY = os.getenv("API_KEY")
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"


def obtener_clima(ciudad: str) -> dict | None:
    params = {
    "q": f"{ciudad},AR",
    "appid": API_KEY,
    "units": "metric",
    "lang": "es"
}
    

    try:
        response = requests.get(BASE_URL, params=params, timeout=10)

        if response.status_code == 401:
            print("\nError 401: API key inválida, faltante o sin activar todavía.")
            print("Revisa el archivo .env y verifica tu clave en OpenWeather.")
            print("Detalle:", response.text)
            return None

        if response.status_code == 404:
            print("\nError 404: no se encontró la ciudad.")
            print("Detalle:", response.text)
            return None

        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as e:
        print("\nError de conexión o de solicitud.")
        print(f"Detalle técnico: {e}")
        return None


def mostrar_clima(data: dict) -> None:
    ciudad = data["name"]
    pais = data["sys"]["country"]
    temperatura = data["main"]["temp"]
    sensacion = data["main"]["feels_like"]
    humedad = data["main"]["humidity"]
    descripcion = data["weather"][0]["description"]
    viento = data["wind"]["speed"]

    print("\n--- CLIMA ACTUAL ---")
    print(f"Ciudad: {ciudad}, {pais}")
    print(f"Temperatura: {temperatura:.1f} °C")
    print(f"Sensación térmica: {sensacion:.1f} °C")
    print(f"Humedad: {humedad}%")
    print(f"Condición: {descripcion.capitalize()}")
    print(f"Viento: {viento} m/s")


def desea_consultar_otra_vez() -> bool:
    while True:
        respuesta = input("\n¿Deseas consultar otra ciudad? (s/n): ").strip().lower()
        if respuesta in ("s", "n"):
            return respuesta == "s"
        print("Entrada inválida. Escribe 's' para sí o 'n' para no.")


def main() -> None:
    print("=" * 45)
    print("           WEATHER APP CLI")
    print("=" * 45)

    if not API_KEY:
        print("No se encontró la API_KEY en el archivo .env")
        print("Portfolio: https://dax-adorno.github.io/")
        return

    while True:
        ciudad = input("\nIngresa una ciudad: ").strip()

        if not ciudad:
            print("Debes ingresar una ciudad.")
        else:
            data = obtener_clima(ciudad)
            if data:
                mostrar_clima(data)

        if not desea_consultar_otra_vez():
            break

    print("\nGracias por usar este proyecto.")
    print("Portfolio: https://dax-adorno.github.io/")


if __name__ == "__main__":
    main()