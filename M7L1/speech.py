import speech_recognition as sr
def transcribir(idioma):
    mic = sr.Microphone() #Microfono
    recog = sr.Recognizer() #Reconocer y procesar el audio

    with mic as audio_file: #Abre el micro como si fuera un archivo de audio
        recog.adjust_for_ambient_noise(audio_file) #Ajustar la sensibilidad del ruido ambiente
        audio = recog.listen(audio_file)# Escucha el audio proveniente del micro y lo guarda en "audio"
        try:
            text = recog.recognize_google(audio, language=idioma)
            
        except sr.UnknownValueError:
            text = "Error"
        except sr.RequestError:
            text = "Error, no se puedo conectar con la API"
        return text