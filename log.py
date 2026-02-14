import os
import webbrowser

ruta = os.path.abspath("vista.html")
webbrowser.open("file://" + ruta)