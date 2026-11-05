from tkinter import filedialog, messagebox
from Models.exportadores import (
    ExportadorCSV,
    ExportadorTXT,
    ExportadorJSON,
    ExportadorPDF
)


class ReportesController:
    def __init__(self, modelo, root):
        self.modelo = modelo
        self.root = root

        self.exportadores = {
            "CSV": ExportadorCSV,
            "TXT": ExportadorTXT,
            "JSON": ExportadorJSON,
            "PDF": ExportadorPDF
        }

    def generar_reporte(self, formato):
        clase_exportador = self.exportadores.get(formato)

        if clase_exportador is None:
            messagebox.showwarning(
                "Formato inválido",
                "Selecciona CSV, TXT, JSON o PDF.",
                parent=self.root
            )
            return

        datos = self.modelo.get_all_products()

        if datos is None:
            messagebox.showerror(
                "Error de conexión",
                "No se pudieron consultar los productos.",
                parent=self.root
            )
            return

        if not datos:
            messagebox.showwarning(
                "Inventario vacío",
                "No hay productos para exportar.",
                parent=self.root
            )
            return

        extension = formato.lower()

        ruta = filedialog.asksaveasfilename(
            parent=self.root,
            title="Guardar reporte",
            initialfile=f"inventario.{extension}",
            defaultextension=f".{extension}",
            filetypes=[(
                f"Archivo {formato}",
                f"*.{extension}"
            )]
        )

        if not ruta:
            return

        try:
            exportador = clase_exportador()
            exportador.exportar(datos, ruta)
        except Exception as error:
            messagebox.showerror(
                "Error al exportar",
                f"No se pudo generar el reporte:\n{error}",
                parent=self.root
            )
            return

        messagebox.showinfo(
            "Reporte generado",
            f"Archivo guardado en:\n{ruta}",
            parent=self.root
        )