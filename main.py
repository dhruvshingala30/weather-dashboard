import streamlit as st
import plotly.express as px
from backend import get_data
from datetime import datetime

# Adding streamlit widgets to the WebApp
st.title("Weather Forecast for the Next Days")
place = st.text_input("Place :")
days = st.slider("Forecast Days", min_value=1, max_value=5,
                 help="Select the days to know the forecast")
option = st.selectbox("Select data to view", ("Temperature", "Sky"))
st.subheader(f"{option} for the next {days} day/s in {place}")

if place :
    try :
        # Getting the filtered data
        filtered_data = get_data(place, days)

        # Matching the users' selection
        if option == "Temperature":
            temperatures = [selected_data["main"]["temp"] / 10 for selected_data in filtered_data]
            dates = [date["dt_txt"] for date in filtered_data]
            figure = px.line(x = dates, y = temperatures, labels = {"x" : "Date", "y" : "Temperature(C)"})
            st.plotly_chart(figure)

        if option == "Sky":
            images = {"Clear": "images/clear.png", "Clouds": "images/cloud.png",
                      "Rain": "images/rain.png", "Snow": "images/snow.png"}

            # Fetching sky conditions
            sky_conditions = [selected_data["weather"][0]["main"] for selected_data in filtered_data]

            # Creating a Date list, removing seconds and changes it's default format
            dates = [datetime.strptime(date["dt_txt"], "%Y-%m-%d %H:%M:%S")
                     .strftime("%a, %b %d %H:%M") for date in filtered_data]

            # Fetching descriptions
            description = [des["weather"][0]["main"] for des in filtered_data]

            # Combining dates and description lists to put on as a caption under the image
            captions = [f"{des}\n\n{date}" for des, date in zip(description, dates)]

            # Generating images according to the sky conditions
            image_paths = [images[condition] for condition in sky_conditions]
            st.image(image_paths, width = 115, caption = captions)
    except KeyError:
        st.error("Please enter a correct place")