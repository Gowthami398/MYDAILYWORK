import tkinter as tk
from tkinter import messagebox, ttk
import requests
import json
from datetime import datetime
import webbrowser

class WeatherApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Weather Forecast - My Daily Work")
        self.root.geometry("600x800")
        self.root.configure(bg='#2c3e50')
        self.root.resizable(False, False)
        
        # API configuration (using OpenWeatherMap API)
        self.api_key = "YOUR_API_KEY_HERE"  # You need to get a free API key from openweathermap.org
        self.base_url = "http://api.openweathermap.org/data/2.5/weather"
        
        self.create_widgets()
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="My Daily Work Weather Forecast", 
                             font=("Arial", 16, "bold"), bg='#2c3e50', fg='white')
        title_label.pack(pady=20)
        
        # Main frame
        main_frame = tk.Frame(self.root, bg='#34495e', relief='raised', bd=3)
        main_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Search frame
        search_frame = tk.Frame(main_frame, bg='#34495e')
        search_frame.pack(pady=20, padx=20, fill='x')
        
        tk.Label(search_frame, text="Enter City Name or ZIP Code:", 
                font=("Arial", 12, "bold"), bg='#34495e', fg='white').pack(anchor='w')
        
        # Input frame
        input_frame = tk.Frame(search_frame, bg='#34495e')
        input_frame.pack(fill='x', pady=10)
        
        self.city_entry = tk.Entry(input_frame, font=("Arial", 14), width=30)
        self.city_entry.pack(side='left', padx=(0, 10))
        self.city_entry.bind('<Return>', lambda e: self.get_weather())
        
        search_button = tk.Button(input_frame, text="🔍 Search Weather", 
                                 command=self.get_weather,
                                 bg='#3498db', fg='white', font=("Arial", 12, "bold"),
                                 padx=20, pady=5)
        search_button.pack(side='right')
        
        # Weather display frame
        self.weather_frame = tk.Frame(main_frame, bg='#34495e')
        self.weather_frame.pack(pady=20, padx=20, fill='both', expand=True)
        
        # Initialize with placeholder
        self.show_placeholder()
        
        # API key info
        api_frame = tk.Frame(self.root, bg='#34495e', relief='sunken', bd=2)
        api_frame.pack(pady=10, padx=20, fill='x')
        
        tk.Label(api_frame, text="API Information:", font=("Arial", 10, "bold"), 
                bg='#34495e', fg='white').pack(anchor='w', padx=5, pady=2)
        
        api_info = tk.Label(api_frame, 
                           text="This app uses OpenWeatherMap API. Get your free API key at: openweathermap.org",
                           font=("Arial", 9), bg='#34495e', fg='#bdc3c7', wraplength=550)
        api_info.pack(anchor='w', padx=5, pady=5)
        
        # Get API key button
        api_button = tk.Button(api_frame, text="Get Free API Key", 
                              command=self.open_api_website,
                              bg='#e74c3c', fg='white', font=("Arial", 9, "bold"),
                              padx=10, pady=2)
        api_button.pack(anchor='w', padx=5, pady=5)
        
    def show_placeholder(self):
        """Show placeholder when no weather data is available"""
        # Clear existing widgets
        for widget in self.weather_frame.winfo_children():
            widget.destroy()
            
        placeholder = tk.Label(self.weather_frame, 
                             text="Enter a city name or ZIP code above\nand click 'Search Weather' to get started!",
                             font=("Arial", 14), bg='#34495e', fg='#bdc3c7',
                             justify='center')
        placeholder.pack(expand=True)
        
    def get_weather(self):
        """Fetch weather data from API"""
        city = self.city_entry.get().strip()
        if not city:
            messagebox.showwarning("Warning", "Please enter a city name or ZIP code!")
            return
            
        # Show loading
        self.show_loading()
        
        try:
            # For demo purposes, we'll use a mock response
            # In a real application, you would use the actual API call
            weather_data = self.get_mock_weather_data(city)
            self.display_weather(weather_data)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to fetch weather data: {str(e)}")
            self.show_placeholder()
            
    def get_mock_weather_data(self, city):
        """Generate mock weather data for demonstration"""
        import random
        
        # Mock weather conditions
        conditions = [
            {"main": "Clear", "description": "clear sky", "icon": "01d"},
            {"main": "Clouds", "description": "scattered clouds", "icon": "03d"},
            {"main": "Rain", "description": "light rain", "icon": "10d"},
            {"main": "Snow", "description": "light snow", "icon": "13d"},
            {"main": "Thunderstorm", "description": "thunderstorm", "icon": "11d"}
        ]
        
        condition = random.choice(conditions)
        
        return {
            "name": city.title(),
            "main": {
                "temp": random.randint(15, 35),
                "feels_like": random.randint(10, 40),
                "humidity": random.randint(30, 90),
                "pressure": random.randint(1000, 1020)
            },
            "weather": [condition],
            "wind": {
                "speed": random.uniform(0, 20)
            },
            "sys": {
                "country": "US",
                "sunrise": datetime.now().timestamp(),
                "sunset": datetime.now().timestamp() + 43200
            },
            "dt": datetime.now().timestamp()
        }
        
    def show_loading(self):
        """Show loading indicator"""
        for widget in self.weather_frame.winfo_children():
            widget.destroy()
            
        loading_label = tk.Label(self.weather_frame, text="Loading weather data...", 
                               font=("Arial", 14), bg='#34495e', fg='white')
        loading_label.pack(expand=True)
        self.root.update()
        
    def display_weather(self, data):
        """Display weather information"""
        # Clear existing widgets
        for widget in self.weather_frame.winfo_children():
            widget.destroy()
            
        # City and country
        location_frame = tk.Frame(self.weather_frame, bg='#34495e')
        location_frame.pack(fill='x', pady=10)
        
        city_label = tk.Label(location_frame, text=f"{data['name']}, {data['sys']['country']}", 
                             font=("Arial", 18, "bold"), bg='#34495e', fg='white')
        city_label.pack()
        
        # Date and time
        date_time = datetime.fromtimestamp(data['dt']).strftime("%A, %B %d, %Y at %I:%M %p")
        date_label = tk.Label(location_frame, text=date_time, 
                             font=("Arial", 12), bg='#34495e', fg='#bdc3c7')
        date_label.pack()
        
        # Weather icon and description
        weather_frame = tk.Frame(self.weather_frame, bg='#34495e')
        weather_frame.pack(pady=20)
        
        # Weather icon (using emoji as placeholder)
        icon_map = {
            "01d": "☀️", "01n": "🌙",
            "02d": "⛅", "02n": "☁️",
            "03d": "☁️", "03n": "☁️",
            "04d": "☁️", "04n": "☁️",
            "09d": "🌧️", "09n": "🌧️",
            "10d": "🌦️", "10n": "🌧️",
            "11d": "⛈️", "11n": "⛈️",
            "13d": "🌨️", "13n": "🌨️",
            "50d": "🌫️", "50n": "🌫️"
        }
        
        icon = icon_map.get(data['weather'][0]['icon'], "🌤️")
        icon_label = tk.Label(weather_frame, text=icon, font=("Arial", 48), 
                             bg='#34495e', fg='white')
        icon_label.pack()
        
        # Temperature
        temp_frame = tk.Frame(weather_frame, bg='#34495e')
        temp_frame.pack(pady=10)
        
        temp_label = tk.Label(temp_frame, text=f"{data['main']['temp']}°C", 
                             font=("Arial", 36, "bold"), bg='#34495e', fg='white')
        temp_label.pack()
        
        feels_like_label = tk.Label(temp_frame, 
                                   text=f"Feels like {data['main']['feels_like']}°C", 
                                   font=("Arial", 12), bg='#34495e', fg='#bdc3c7')
        feels_like_label.pack()
        
        # Weather description
        desc_label = tk.Label(weather_frame, 
                             text=data['weather'][0]['description'].title(), 
                             font=("Arial", 14), bg='#34495e', fg='white')
        desc_label.pack()
        
        # Details frame
        details_frame = tk.Frame(self.weather_frame, bg='#34495e')
        details_frame.pack(pady=20, fill='x')
        
        # Create a grid for details
        details = [
            ("Humidity", f"{data['main']['humidity']}%", "💧"),
            ("Pressure", f"{data['main']['pressure']} hPa", "🌡️"),
            ("Wind Speed", f"{data['wind']['speed']:.1f} m/s", "💨"),
            ("Visibility", "10 km", "👁️")
        ]
        
        for i, (label, value, icon) in enumerate(details):
            detail_frame = tk.Frame(details_frame, bg='#34495e', relief='sunken', bd=1)
            detail_frame.grid(row=i//2, column=i%2, padx=5, pady=5, sticky='nsew')
            
            tk.Label(detail_frame, text=f"{icon} {label}", 
                    font=("Arial", 10, "bold"), bg='#34495e', fg='#bdc3c7').pack(anchor='w', padx=5, pady=2)
            tk.Label(detail_frame, text=value, 
                    font=("Arial", 12), bg='#34495e', fg='white').pack(anchor='w', padx=5, pady=2)
            
        # Configure grid weights
        details_frame.grid_columnconfigure(0, weight=1)
        details_frame.grid_columnconfigure(1, weight=1)
        
        # Sunrise/Sunset frame
        sun_frame = tk.Frame(self.weather_frame, bg='#34495e')
        sun_frame.pack(pady=20, fill='x')
        
        sunrise_time = datetime.fromtimestamp(data['sys']['sunrise']).strftime("%I:%M %p")
        sunset_time = datetime.fromtimestamp(data['sys']['sunset']).strftime("%I:%M %p")
        
        sun_details = [
            ("🌅 Sunrise", sunrise_time),
            ("🌇 Sunset", sunset_time)
        ]
        
        for i, (label, time) in enumerate(sun_details):
            sun_detail_frame = tk.Frame(sun_frame, bg='#34495e', relief='sunken', bd=1)
            sun_detail_frame.grid(row=0, column=i, padx=5, pady=5, sticky='nsew')
            
            tk.Label(sun_detail_frame, text=label, 
                    font=("Arial", 10, "bold"), bg='#34495e', fg='#bdc3c7').pack(anchor='w', padx=5, pady=2)
            tk.Label(sun_detail_frame, text=time, 
                    font=("Arial", 12), bg='#34495e', fg='white').pack(anchor='w', padx=5, pady=2)
            
        sun_frame.grid_columnconfigure(0, weight=1)
        sun_frame.grid_columnconfigure(1, weight=1)
        
    def open_api_website(self):
        """Open OpenWeatherMap website to get API key"""
        webbrowser.open("https://openweathermap.org/api")
        
    def make_api_call(self, city):
        """Make actual API call to OpenWeatherMap"""
        params = {
            'q': city,
            'appid': self.api_key,
            'units': 'metric'
        }
        
        response = requests.get(self.base_url, params=params)
        response.raise_for_status()
        return response.json()

def main():
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()

if __name__ == "__main__":
    main() 