#IMPORTS
from kivy.properties import ObjectProperty
from kivymd.app import MDApp
import re
import os
import csv
from kivy.uix.label import Label
from kivy.config import Config
from kivy.lang import Builder
from kivymd.theming import ThemeManager
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivymd.uix.floatlayout import MDFloatLayout
from kivymd.uix.screen import MDScreen
from kivymd.uix.backdrop import MDBackdrop
from kivymd.uix.swiper import MDSwiper, MDSwiperItem
from kivymd.uix.textfield import MDTextField
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.label import MDLabel
from kivy.metrics import dp, sp
from kivymd.uix.button import MDRectangleFlatButton, MDFlatButton
from kivy.animation import Animation
from kivy.uix.behaviors import ButtonBehavior

#IMPORTS

#CONFIG

Config.set('graphics' , 'width' , '510')
Config.set('graphics' , 'height' , '1067')
Config.write()
current_directory = os.getcwd()
global backdrop_down
backdrop_down = 1

#CONFIG

#APP
class BezelMDLabel(ButtonBehavior , MDLabel): 
    pass
 
class MainScreen(MDScreen):
    def button_press(self,button):
        field = self.ids.field
        field.text = field.text + button
    def clear_contents(self): 
        self.ids.field.text = ""
    def change_polarity(self,number):
        num = float(number)
        result = -num if num >= 0 else abs(num)
        return str(int(result)) if result.is_integer() else str(result)
    def plusminus(self):
        try:  
            save_text = self.ids.field.text
            text = self.ids.field.text
            elements = re.split(r"(\+|\-|\*|\/)" , text)
            print(elements)
            try: 
                if elements[-2] == '-': 
                    elements[-2] = '+'
                    result = ''.join(elements)
                    self.ids.field.text = str(result)
                
                elif len(elements) == 1: 
                    subject = self.change_polarity(elements)
                    result = ''.join(subject)
                    self.ids.field.text = str(result)
                     
                else: 
                    old_subject = elements[-1]
                    subject = self.change_polarity(old_subject)
                    last_index = save_text.rfind(old_subject)
                    result = save_text[:last_index] + subject + save_text[last_index + len(old_subject):]
                    self.ids.field.text = str(result)
            except IndexError:
                print('IndexError')
                pass
        except ValueError: 
            pass
    def calculate(self):
        try: 
            equation = self.ids.field.text
            answer = eval(equation)
            self.ids.field.text = str(answer)
        except SyntaxError: 
            pass


#Code for the Custom Backdrop behavior
class CustomBackdrop(MDBackdrop):
    front_layer = ObjectProperty()
    open_progress = dp(250)

#APP

#BUILD
class WindowManager(ScreenManager):
    pass

class App(MDApp):
    def build(self):
        theme_cls = ThemeManager()

        theme_cls.theme_style = "Dark"
        theme_cls.primary_palette = "LightBlue"
        theme_cls.primary_hue = "400"
        theme_cls.accent_palette = "DeepPurple"
        theme_cls.accent_hue = "500"

        self.theme_cls = theme_cls

        kv = Builder.load_file("appp.kv")
        return kv

#This code moves the backdrop front layer and the FAB to match
    def fab_action(self):
        global backdrop_down
        backdrop = self.root.get_screen("main").ids.backdrop
        backdrop.open(-backdrop.height / 2.4)
        fab = self.root.get_screen("main").ids.fab
        backdrop.header_text = ''
        if backdrop_down == 1:
            fab.pos_hint = {'right': .9 , 'top': .555}
            backdrop_down = 2
        elif backdrop_down == 2:
            fab.pos_hint = {'right': .9 , 'top': .97}
            backdrop_down = 1

if __name__ == "__main__":
    App().run()

#BUILD