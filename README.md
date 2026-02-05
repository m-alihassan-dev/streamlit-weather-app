# 🌤️ Weather App

A simple and interactive weather application built with Streamlit that provides real-time weather information for any city.

## Features

- 🔍 Search weather information by city name
- 🌡️ Display current temperature (Celsius or Fahrenheit)
- 🌬️ Show wind speed
- 💧 Display humidity levels
- 🤗 Show "feels like" temperature
- 📍 Display location details and local time
- 🎨 Clean and interactive user interface

## Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/streamlit-weather-app.git
cd streamlit-weather-app
```

2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Setup

1. Get a free API key from [WeatherAPI.com](https://www.weatherapi.com/)

2. Open `app.py` and replace `YOUR_API_KEY_HERE` with your actual API key:
```python
API_KEY = "your_actual_api_key_here"
```

## Usage

Run the application using Streamlit:
```bash
streamlit run app.py
```

The app will start in your default browser. Use the sidebar to:
- Enter a city name
- Select temperature unit (Celsius or Fahrenheit)
- Click "Get Weather" to display weather information

## Dependencies

- **streamlit**: Web app framework for building interactive applications
- **requests**: HTTP library for making API calls to WeatherAPI

## Project Structure

```
streamlit-weather-app/
├── app.py              # Main application file
├── requirements.txt    # Project dependencies
└── README.md          # Project documentation
```

## API Used

This app uses the [WeatherAPI.com](https://www.weatherapi.com/) API to fetch real-time weather data.

## License

This project is open source and available under the MIT License.

## Author

Created with ❤️ for weather enthusiasts
