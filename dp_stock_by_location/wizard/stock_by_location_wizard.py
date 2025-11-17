from odoo import models, fields

class StockByLocationWizard(models.TransientModel):
    _name = 'stock.by.location.wizard'
    _description = 'Stock By Location Wizard'

    product_ids = fields.Many2many('product.product', string='Products')
    location_ids = fields.Many2many('stock.location', string='Locations')
    include_child = fields.Boolean('Include Child Locations', default=True)
    inventory_at_date = fields.Datetime('Inventory At Date')

    def action_generate_report(self):
        self.ensure_one()
        Result = self.env['stock.by.location.result']
        Result.search([]).unlink()

        products = self.product_ids or self.env['product.product'].search([])
        locations = self.location_ids or self.env['stock.location'].search([('usage', '=', 'internal')])

        vals_list = []
        for loc in locations:
            if self.include_child:
                loc_ids = self.env['stock.location'].search([('id', 'child_of', loc.id)]).ids
            else:
                loc_ids = [loc.id]

            for product in products:
                qty = self._compute_qty(product, loc_ids)
                if qty:
                    vals_list.append({
                        'product_id': product.id,
                        'location_id': loc.id,
                        'qty': qty,
                        'inventory_at_date': self.inventory_at_date,
                    })

        if vals_list:
            Result.create(vals_list)

        return {
            'type': 'ir.actions.act_window',
            'name': 'Stock By Location',
            'res_model': 'stock.by.location.result',
            'view_mode': 'tree,pivot',
            'target': 'current',
        }

    def _compute_qty(self, product, loc_ids):
        Quant = self.env['stock.quant']
        MoveLine = self.env['stock.move.line']

        if not self.inventory_at_date:
            quants = Quant.search([
                ('product_id', '=', product.id),
                ('location_id', 'in', loc_ids)
            ])
            return sum(quants.mapped('quantity'))

        date = self.inventory_at_date

        incoming = MoveLine.search([
            ('product_id', '=', product.id),
            ('location_dest_id', 'in', loc_ids),
            ('date', '<=', date),
            ('state', '=', 'done'),
        ])
        outgoing = MoveLine.search([
            ('product_id', '=', product.id),
            ('location_id', 'in', loc_ids),
            ('date', '<=', date),
            ('state', '=', 'done'),
        ])

        return sum(incoming.mapped('qty_done')) - sum(outgoing.mapped('qty_done'))
