from tkinter import *
from tkinter import ttk
from googletrans import Translator

translator = Translator()

# Language dictionary
languages = {
    "English": "en",
    "Hindi": "hi",
    "Telugu": "te",
    "Tamil": "ta",
    "French": "fr",
    "Spanish": "es"
}

# Translate function
def translate_text():
    text = input_text.get("1.0", END)

    src_lang = languages[source_lang.get()]
    dest_lang = languages[target_lang.get()]

    result = translator.translate(text, src=src_lang, dest=dest_lang)

    output_text.delete("1.0", END)
    output_text.insert(END, result.text)

# Window
root = Tk()
root.title("Language Translator")
root.geometry("500x450")

Label(root, text="Enter Text").pack()

input_text = Text(root, height=5, width=40)
input_text.pack()

# Source Language Dropdown
Label(root, text="Select Source Language").pack()
source_lang = ttk.Combobox(root, values=list(languages.keys()))
source_lang.pack()
source_lang.set("English")

# Target Language Dropdown
Label(root, text="Select Target Language").pack()
target_lang = ttk.Combobox(root, values=list(languages.keys()))
target_lang.pack()
target_lang.set("Hindi")

Button(root, text="Translate", command=translate_text).pack(pady=10)

Label(root, text="Translated Text").pack()

output_text = Text(root, height=5, width=40)
output_text.pack()

root.mainloop()