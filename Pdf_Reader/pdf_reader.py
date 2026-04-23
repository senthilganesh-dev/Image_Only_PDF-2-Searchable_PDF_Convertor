from ocrmypdf import ocr
from tkinter import *
from tkinter.messagebox import showerror, showinfo
import os

def screen(root):
    Label(root, text="Image PDF to Searchable PDF", bg="white").pack()
    Label(root, text="File_Path :").pack(padx=10, pady=10)

    entry = Entry(root, width=50)
    entry.pack()

    Button(
        root,
        text="Convert",
        command=lambda: convertor(entry.get()) if entry.get() else showerror("Error", "Please enter a file path")
    ).pack(pady=10)


def convertor(input_file):
    pdf_file=f"{input_file}.pdf"
    if not os.path.exists(pdf_file):   
        showerror("File not Found", "Invalid file location")
        return

    try:
        folder = os.path.dirname(pdf_file)
        output_file = os.path.join(folder, f"{input_file}_cov.pdf")
        ocr(pdf_file, output_file, skip_text=True)
        showinfo("Success", f"File saved at:\n{input_file}_cov.pdf")
    except Exception as e:
        showerror("Error", str(e))


if __name__ == "__main__":
    root = Tk()
    root.title("pdf2OCR")
    root.geometry("400x150")
    screen(root)
    root.mainloop()
