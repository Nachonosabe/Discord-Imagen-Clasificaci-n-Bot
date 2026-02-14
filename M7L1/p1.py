def tracductor(text, idiomatra):
    from googletrans import Translator
    translator = Translator()
    
    translated = translator.translate(text, dest=idiomatra)
    print("🌍 Traducción al español:", translated.text)