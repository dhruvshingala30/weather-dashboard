# import os
# from dotenv import load_dotenv
import streamlit as st
import requests

# Loading an API KEY from .env file
# load_dotenv()
# API_KEY = os.getenv("API_KEY")

API_KEY = st.secrets["API_KEY"]

# Defining a function which gets data from user and returns Data from API
def get_data(place, forecast_days) :
    """
    This function will receive 3 values from user(City, Days & Option).
    Will calculate the data and return the filtered data as per users selection.

    :param place: city_name
    :param forecast_days: the_number_of_days_tobe_forecasted
    :return: filtered_data
    """

    # Getting the URL response
    url = f"https://api.openweathermap.org/data/2.5/forecast?q={place}&appid={API_KEY}"
    data = requests.get(url).json()

    # Filtering out the required data from the Dataset
    filtered_data = data["list"]
    nr_values = forecast_days * 8
    filtered_data = filtered_data[:nr_values]

    return filtered_data

# Calling the function only if it runs from this particular file
if __name__ == "__main__":
    print(get_data(place="Tokyo", forecast_days = 3))