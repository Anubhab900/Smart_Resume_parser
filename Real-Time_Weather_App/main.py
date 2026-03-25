import streamlit as st
import requests
from datetime import datetime,timezone

## API Key for OpenWeather API
API_KEY="1e63b6d11e5fe2f914af2eed7dcaf35c"

## Background Image:
def add_bg():
    st.markdown(
        """
        <style>
        .stApp {
            background-image: url("");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

add_bg()


## Basic Configuration:
st.title("🌦 Real-Time Weather")

city = st.text_input("Enter City").capitalize()
st.header(city)

st.text(f"Weather forecast for {city} : ")


## Units Convertion/Choice 
unit= st.toggle("°C/°F")

if unit:
    units = "imperial"
    symbol = "°F"
else:
    units = "metric"
    symbol = "°C"

url_5_Day_forcast=f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
url=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

# Cuurent Weather:
if st.button("Get Weather",width="stretch",type="secondary" ):

    data=requests.get(url).json()
    
    weather = data["weather"][0]
    icon_code = weather["icon"]
    icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"
    

    st.header(f"Weather in {city}")
    
   
    st.write("Condition :", weather["main"])
    st.write("Description :", weather["description"])
    
    time = datetime.fromtimestamp(data["dt"],tz=timezone.utc)
    st.write("Time : ",time,"UTC")

    col1, col2 = st.columns([1,2],vertical_alignment="center")
    with col1:
       st.image(icon_url)

    with col2:
       st.metric("Temperature", f'{data["main"]["temp"]} °C')

    col3,col4=st.columns(2)
    col3= st.write("Feels like : ", data["main"]["feels_like"],"°C")
    col4= st.write("Pressure : ",data["main"]["pressure"],"hPa")
    
    # Convert timestamps
    
    sunrise = datetime.fromtimestamp(data["sys"]["sunrise"],tz=timezone.utc)
    sunset = datetime.fromtimestamp(data["sys"]["sunset"],tz=timezone.utc)

    col5,col6,col7=st.columns(3)
    col5= st.write("Sunrise",sunrise)
    col6 = st.write("Sunset",sunset)
    col7 = st.write("Humidity",data["main"]["humidity"],"%")


## 5 day forcast:
if st.button("5 day forecast",width="stretch",type="secondary"):

    data=requests.get(url_5_Day_forcast).json()


    if "list" in data:
        for forecast in data["list"]:
            #st.write(forecast)

            weather_1 = forecast["weather"][0]
            icon_code = weather_1["icon"]
            icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"


            time = datetime.fromtimestamp(forecast["dt"], tz=timezone.utc)
            

            col1, col2, col3, col4, col5, col6 = st.columns(6)

            icon_code = forecast["weather"][0]["icon"]
            icon_url = f"https://openweathermap.org/img/wn/{icon_code}@2x.png"

            with col1:
                st.write("Time")
                st.write(time.strftime("%H:%M"), "UTC")

            with col2:
                st.write("Date")
                st.write(forecast["dt_txt"])

            with col3:
                st.write("Temperature")
                st.write(f'{forecast["main"]["temp"]} {symbol}')

            with col4:
                st.write("Condition")
                st.write(forecast["weather"][0]["main"])

            with col5:
                st.write("Description")
                st.write(forecast["weather"][0]["description"])

            with col6:
                st.image(icon_url, width=60)

                             
    else:
        st.error("Forecast data not available")
        st.write(data)
        






    


