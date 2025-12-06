import os
import sys
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager
from ui.screens import LoginScreen, RegisterScreen, WelcomeScreen, DashboardScreen, ResultsScreen, HomeScreen

def resource_path(relative_path):
    """ Get absolute path to resource, works for dev and for PyInstaller """
    try:
        # PyInstaller creates a temp folder and stores path in _MEIPASS
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

from kivy.properties import ListProperty, StringProperty
from kivy.core.window import Window
Window.icon = 'icon.ico'

class RxShieldApp(App):
    # Theme Properties
    bg_color = ListProperty([0.94, 0.97, 1, 1]) # Light Medical Blue
    card_color = ListProperty([1, 1, 1, 1])
    text_color = ListProperty([0, 0, 0, 1])
    primary_color = ListProperty([0.0, 0.6, 0.6, 1]) # Teal
    secondary_color = ListProperty([0.2, 0.5, 0.8, 1]) # Blue
    is_dark_mode = False
    
    # Theme Icon: 🌤️ for Light Mode, 🛌 for Dark Mode (as requested)
    theme_icon = StringProperty('🌤️')

    def toggle_theme(self):
        self.is_dark_mode = not self.is_dark_mode
        if self.is_dark_mode:
            self.bg_color = [0.12, 0.12, 0.12, 1] # Dark Grey
            self.card_color = [0.18, 0.18, 0.18, 1]
            self.text_color = [0.9, 0.9, 0.9, 1]
            self.primary_color = [0.0, 0.8, 0.8, 1] # Brighter Teal
            self.secondary_color = [0.4, 0.7, 1, 1] # Brighter Blue
            self.theme_icon = '🛌'
        else:
            self.bg_color = [0.94, 0.97, 1, 1]
            self.card_color = [1, 1, 1, 1]
            self.text_color = [0, 0, 0, 1]
            self.primary_color = [0.0, 0.6, 0.6, 1]
            self.secondary_color = [0.2, 0.5, 0.8, 1]
            self.theme_icon = '🌤️'

    def open_link(self, url):
        import webbrowser
        webbrowser.open(url)

    def build(self):
        # Load KV file using resource_path
        kv_path = resource_path(os.path.join('ui', 'rx_shield.kv'))
        Builder.load_file(kv_path)
        
        # Import AdminDashboard here to avoid circular imports if any, or just ensure it's imported in screens.py and available
        from ui.screens import AdminDashboard, HistoryScreen, PharmacyLocatorScreen
        
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(RegisterScreen(name='register'))
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(WelcomeScreen(name='welcome'))
        sm.add_widget(DashboardScreen(name='dashboard'))
        sm.add_widget(ResultsScreen(name='results'))
        sm.add_widget(AdminDashboard(name='admin_dashboard'))
        sm.add_widget(HistoryScreen(name='history'))
        sm.add_widget(PharmacyLocatorScreen(name='pharmacy_locator'))
        
        return sm

if __name__ == '__main__':
    RxShieldApp().run()
