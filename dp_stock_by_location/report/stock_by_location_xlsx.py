from odoo.addons.report_xlsx.report.report_xlsx import ReportXlsx

class StockByLocationXlsx(ReportXlsx):

    def generate_xlsx_report(self, workbook, data, lines):
        sheet = workbook.add_worksheet("Stock By Location")

        bold = workbook.add_format({'bold': True})

        headers = ["Product", "Location", "Quantity", "Inventory At Date"]
        for col, header in enumerate(headers):
            sheet.write(0, col, header, bold)

        row = 1
        for rec in lines:
            sheet.write(row, 0, rec.product_id.display_name)
            sheet.write(row, 1, rec.location_id.complete_name)
            sheet.write(row, 2, rec.qty)
            sheet.write(row, 3, str(rec.inventory_at_date or ""))
            row += 1

StockByLocationXlsx("report.stock.by.location.xlsx",
                    "stock.by.location.result")
