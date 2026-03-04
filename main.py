import os
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from docx2pdf import convert as doc_to_pdf
from pdf2docx import Converter

def convert_word_to_pdf(input_path, output_path):
    doc_to_pdf(input_path, output_path)

def convert_pdf_to_word(input_path, output_path):
    cv = Converter(input_path)
    cv.convert(output_path)
    cv.close()

# GUI

class ConverterApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Universal Document Converter")
        self.root.geometry("450x300")
        self.root.eval('tk::PlaceWindow . center')

        self.input_file = ""

        tk.Label(root, text="Document Converter", font=("Helvetica", 16, "bold")).pack(pady=15)
        self.btn_browse = tk.Button(root, text="1. Select File", command=self.browse_file, width=20)
        self.btn_browse.pack(pady=5)

        self.lbl_file = tk.Label(root, text="No file selected", fg="gray")
        self.lbl_file.pack(pady=5)

        tk.Label(root, text="2. Select Output Format:").pack(pady=5)
        self.format_var = tk.StringVar()
        self.combo_format = ttk.Combobox(root, textvariable=self.format_var, state="readonly", width=17)
        self.combo_format['values'] = (".pdf", ".docx")
        self.combo_format.current(0)
        self.combo_format.pack(pady=5)

        self.btn_convert = tk.Button(root, text="3. Convert!", command=self.process_conversion, bg="green", fg="white", font=("Helvetica", 12, "bold"), width=15)
        self.btn_convert.pack(pady=20)

    def browse_file(self):
        filepath = filedialog.askopenfilename(
            title="Select a Document",
            filetypes=(("Word & PDF files", "*.docx *.pdf"), ("All files", "*.*"))
        )
        if filepath:
            self.input_file = filepath
            self.lbl_file.config(text=os.path.basename(filepath), fg="black")

    def process_conversion(self):
        if not self.input_file:
            messagebox.showwarning("Warning", "Please select a file to convert!")
            return

        input_ext = os.path.splitext(self.input_file)[1].lower()
        output_ext = self.format_var.get()
        output_file = os.path.splitext(self.input_file)[0] + "_converted" + output_ext

        self.btn_convert.config(state=tk.DISABLED, text="Convertingg...")
        self.root.update()

        try:
            if input_ext in ['.docx', '.doc'] and output_ext == '.pdf':
                convert_word_to_pdf(self.input_file, output_file)
                messagebox.showinfo("Success", f"File successfully converted to PDF!\nSaved as: {os.path.basename(output_file)}")
            
            elif input_ext == '.pdf' and output_ext == '.docx':
                convert_pdf_to_word(self.input_file, output_file)
                messagebox.showinfo("Success", f"File successfully converted to Word!\nSaved as: {os.path.basename(output_file)}")
            
            elif input_ext == output_ext:
                messagebox.showinfo("Oops", "input and output formats are the same. Nothing to convert!")
                
            else:
                messagebox.showerror("Error", f"Converting from {input_ext} to {output_ext} is not supported yet.")

        except Exception as e:
            messagebox.showerror("Conversion Error", f"An error occurred:\n{str(e)}")

        finally:
            self.btn_convert.config(state=tk.NORMAL, text="3. Convert!")

if __name__ == "__main__":
    root = tk.Tk()
    app = ConverterApp(root)
    root.mainloop()