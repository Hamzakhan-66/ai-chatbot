from langdetect import detect


class Translator:

    def detect_language(self, text):

        try:
            language = detect(text)
            return f"Detected Language: {language}"

        except:
            return "Language detection failed"