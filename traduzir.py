import PyPDF2

def pdf_para_txt(arquivo_pdf, arquivo_txt):
    with open(arquivo_pdf, "rb") as pdf:
        leitor = PyPDF2.PdfReader(pdf)
        with open(arquivo_txt, "w", encoding="utf-8") as txt:
            for pagina in leitor.pages:
                texto = pagina.extract_text()
                if texto:
                    txt.write(texto + "\n")

# Exemplo de uso
#pdf_para_txt("Notes_241216_185324.pdf", "artigo1.txt")
pdf_para_txt("2007-art-7_cópia.pdf", "artigo1.txt")
