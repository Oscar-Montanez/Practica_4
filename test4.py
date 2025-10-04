import PyPDF2
import pyttsx3

path = open('COTIZACION.pdf', 'rb')
pdf_reader = PyPDF2.PdfReader(path) 
speak = pyttsx3.init()

for pages in pdf_reader.pages:
    text = pages.extract_text()
    speak.say(text)
    speak.runAndWait()
speak.stop()