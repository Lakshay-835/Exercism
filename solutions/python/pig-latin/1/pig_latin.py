import re

PATTERN = re.compile(r'^([^aeiou]*qu|[^aeiouy]+(?=y)|[^aeiou]*)(.*)$', re.IGNORECASE)

def translate(text):
    translated_words = []
    for word in text.split():
        if word.startswith(('a', 'e', 'i', 'o', 'u', 'xr', 'yt')):
            translated_words.append(word + 'ay')
        else:
            consonants, rest = PATTERN.match(word).groups()
            translated_words.append(rest + consonants + 'ay')
    return ' '.join(translated_words)