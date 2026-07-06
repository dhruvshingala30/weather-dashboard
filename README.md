# 🌦️ Weather Forecast Dashboard

A Python-based interactive weather dashboard built with Streamlit.  
The application allows users to search for any city and view upcoming weather forecasts including temperature trends and sky conditions.

The project fetches real-time weather data using a Weather API and presents it in a simple visual dashboard.

---

## 🚀 Features

- 🔍 Search weather forecast by city name
- 📅 Select number of forecast days
- 🌡️ View temperature forecast using interactive charts
- ☁️ View sky conditions with weather icons
- 🌧️ Supports multiple weather conditions:
  - Clear
  - Clouds
  - Rain
  - Snow
- 📆 Displays forecast date and time
- 🎛️ Simple Streamlit user interface

---

## 🖥️ Demo

Example dashboard:

```
Weather Forecast for the Next Days

Place:
Ahmedabad

Forecast Days:
3

Temperature:
📈 Interactive temperature chart

Sky:
🌧️
Rain
2026-07-06
15:00:00
```

---

## 🛠️ Technologies Used

- Python
- Streamlit
- Requests
- Weather API

---

## 📁 Project Structure

```
weather-dashboard/

│── main.py
│── backend.py
│── requirements.txt
│── README.md
│── .env

│── images/
│   ├── clear.png
│   ├── cloud.png
│   ├── rain.png
│   └── snow.png
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/dhruvshingala30/weather-dashboard.git
```

Move into the project folder:

```bash
cd weather-dashboard
```

Create virtual environment:

```bash
python -m venv .venv
```

Activate environment:

Mac/Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## 🔑 Environment Variables

Create a `.env` file:

```
API_KEY=your_weather_api_key_here
```

---

## ▶️ Run Application

```bash
streamlit run main.py
```

Then open:

```
http://localhost:8501
```

---

## 📸 Screenshots

![](images/temperature-dashboard.png "temperature-dashboard")
![](images/sky-conditions-dashboard.png "sky-conditions-dashboard")

---

## 🔮 Future Improvements

- Add humidity information
- Add wind speed data
- Add sunrise and sunset timings
- Add location detection
- Add hourly weather charts
- Improve UI design

---

## 👨‍💻 Author

**Dhruv Shingala**

Built while learning Python, APIs, and Streamlit.

---

## 📚 What I Learned

While building this project, I practiced and improved my understanding of:

- Fetching real-time data from REST APIs
- Handling JSON responses and extracting required information
- Building interactive dashboards using Streamlit
- Creating data visualizations with Python
- Managing API keys securely using environment variables
- Structuring a Python project for readability and maintainability
- Handling user inputs and dynamically updating the UI