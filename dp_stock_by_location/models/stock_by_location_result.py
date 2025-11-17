from odoo import models, fields

class StockByLocationResult(models.TransientModel):
    _name = 'stock.by.location.result'
    _description = 'Stock By Location Result'

    product_id = fields.Many2one('product.product', string='Product')
    location_id = fields.Many2one('stock.location', string='Location')
    qty = fields.Float(string='Quantity')
    inventory_at_date = fields.Datetime(string='Inventory At Date')
