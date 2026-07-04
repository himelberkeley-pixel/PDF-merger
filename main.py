from PyPDF2 import PdfMerger
AllPdfFiles = ["file1.pdf", "file2.pdf", "file3.pdf"]

OurMerger = PdfMerger()

for NewPdf in AllPdfFiles:
    OurMerger.append(NewPdf)

OurMerger.write("merged.pdf")
OurMerger.close()