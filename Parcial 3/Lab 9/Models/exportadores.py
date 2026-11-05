import csv
import json
from decimal import Decimal
from fpdf import FPDF


class Exportador:
    def exportar(self, datos, ruta_archivo):
        raise NotImplementedError(
            "Este método debe implementarse en la clase hija."
        )


class ExportadorCSV(Exportador):
    def exportar(self, datos, ruta_archivo):
        with open(
            ruta_archivo, "w", newline="", encoding="utf-8-sig"
        ) as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(["ID", "Nombre", "Precio", "Stock"])

            for producto in datos:
                escritor.writerow([
                    producto["id_product"],
                    producto["name"],
                    producto["price"],
                    producto["stock"]
                ])


class ExportadorTXT(Exportador):
    def exportar(self, datos, ruta_archivo):
        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            archivo.write("--- REPORTE DE PRODUCTOS ---\n\n")

            for producto in datos:
                archivo.write(
                    f'ID: {producto["id_product"]} | '
                    f'Nombre: {producto["name"]} | '
                    f'Precio: ${producto["price"]:.2f} | '
                    f'Stock: {producto["stock"]}\n'
                )


class ExportadorJSON(Exportador):
    def exportar(self, datos, ruta_archivo):
        # MySQL devuelve el precio como Decimal.
        # Lo convertimos a texto para conservar los centavos.
        productos = [
            {
                clave: str(valor) if isinstance(valor, Decimal) else valor
                for clave, valor in producto.items()
            }
            for producto in datos
        ]

        with open(ruta_archivo, "w", encoding="utf-8") as archivo:
            json.dump(
                productos,
                archivo,
                ensure_ascii=False,
                indent=4
            )


class ExportadorPDF(Exportador):
    def exportar(self, datos, ruta_archivo):
        pdf = FPDF()
        pdf.set_auto_page_break(auto=True, margin=15)
        pdf.add_page()

        pdf.set_font("Arial", "B", 16)
        pdf.cell(
            0, 10,
            txt="Reporte de inventario",
            ln=True,
            align="C"
        )
        pdf.ln(8)
        pdf.set_font("Arial", size=11)

        for producto in datos:
            texto = (
                f'ID: {producto["id_product"]}\n'
                f'Producto: {producto["name"]}\n'
                f'Precio: ${producto["price"]:.2f} | '
                f'Stock: {producto["stock"]}'
            )

            # Arial integrada admite caracteres latinos.
            # Otros símbolos se sustituyen para evitar errores.
            texto = texto.encode(
                "latin-1", errors="replace"
            ).decode("latin-1")

            pdf.multi_cell(0, 7, txt=texto)
            pdf.ln(4)

        pdf.output(str(ruta_archivo))