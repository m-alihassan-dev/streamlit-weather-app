import streamlit as st
import requests

st.set_page_config(page_title="Weather App", page_icon="🌤️")

st.title("🌤️ Weather App")
st.divider()

API_KEY = "YOUR_API_KEY_HERE"

with st.sidebar:
    st.header("🔍 Search Settings")
    city = st.text_input("City Name", placeholder="e.g. New York")
    unit = st.radio("Temperature Unit", ["Celsius", "Fahrenheit"])
    search_button = st.button("Get Weather", use_container_width=True)

if search_button:
    if not city.strip():
        st.warning("Please Enter a City Name")
    else:
        url = f"https://api.weatherapi.com/v1/current.json?key={API_KEY}&q={city}&aqi=no"

        try:
            response = requests.get(url)
            data = response.json()

            if response.status_code == 200 and "error" not in data:
                loc = data["location"]
                cur = data["current"]

                temp_val = cur["temp_c"] if unit == "Celsius" else cur["temp_f"]
                temp_unit = "°C" if unit == "Celsius" else "°F"

                with st.container(border=True):
                    st.header(f"📍 {loc['name']}, {loc['country']}")
                    st.caption(f"🕒 Local Time: {loc['localtime']}")

                    col1, col2, col3 = st.columns(3)

                    with col1:
                        st.image(f"https:{cur['condition']['icon']}", width=100)
                        st.write(f"**{cur['condition']['text']}**")

                    with col2:
                        st.metric("🌡️ Temperature", f"{temp_val}{temp_unit}")
                        st.metric("🌬️ Wind Speed", f"{cur['wind_kph']} km/h")
                    
                    with col3:
                        st.metric("💧 Humidity", f"{cur['humidity']}%")
                        st.metric("🤗 Feels Like", f"{cur['feelslike_c'] if unit == 'Celsius' else cur['feelslike_f']}{temp_unit}")

            elif "error" in data:
                st.error(f"❌ Error: {data['error']['message']}")
            
            else:
                st.error("Failed to Connect to the Weather Service")
            
        except Exception as e:
            st.error(f"Connection Error: {e}")

else:
    st.info("👈 Enter a City in Sidebar to Get Started")                
