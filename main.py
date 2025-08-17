import requests
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("KEY_WEATHER")
weather_url = os.getenv("WEATHER_URL")

def get_weather(city):
 
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric",
        "lang": "es"  
    }
    
    try:
        response = requests.get(weather_url, params=params)
        response.raise_for_status()  
        
        data = response.json()
        return {
            "ciudad": data["name"],
            "temperatura": f"{data['main']['temp']}°C",
            "sensacion_termica": f"{data['main']['feels_like']}°C",
            "descripcion": data["weather"][0]["description"].capitalize(),
            "humedad": f"{data['main']['humidity']}%",
            "presion": f"{data['main']['pressure']} hPa",
            "viento": f"{data['wind']['speed']} m/s",
            "visibilidad": f"{data.get('visibility', 'N/A')} metros"
        }
        
    except requests.exceptions.RequestException as e:
        return {"error": f"Error al consultar el clima: {str(e)}"}
    except KeyError:
        return {"error": "Datos incompletos recibidos de la API"}

def main():
    
        city = input("\nIngrese el nombre de la ciudad (o 'salir' para terminar): ")
        
     
        weather_data = get_weather(city)
        
        if "error" in weather_data:
            print(f"\n❌ Error: {weather_data['error']}")
        else:
            print("\n🌦 Información del clima:")
            print(f"🏙 Ciudad: {weather_data['ciudad']}")
            print(f"🌡 Temperatura: {weather_data['temperatura']}")
            print(f"🤗 Sensación térmica: {weather_data['sensacion_termica']}")
            print(f"📝 Descripción: {weather_data['descripcion']}")
            print(f"💧 Humedad: {weather_data['humedad']}")
            print(f"🎈 Presión: {weather_data['presion']}")
            print(f"🌬 Viento: {weather_data['viento']}")
            print(f"👀 Visibilidad: {weather_data['visibilidad']}")

if __name__ == "__main__":
    main()