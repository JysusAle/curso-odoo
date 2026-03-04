from odoo import models,fields

class EstatePropertyOffer(models.Model):

    _name = 'estate.property.offer'
    _description = 'oferta de compra'
    _order = 'price desc'

    price = fields.Float(string='Precio')
    status = fields.Selection(
        string='Estado',
        selection=[
            ('accepted', 'Accepted'),
            ('refused', 'Refused')

        ], copy=False,
    )

    property_id = fields.Many2one(
        comodel_name='estate.property',
        string = "propiedad",
        required = True,
        ondelete='cascade'
    )

    partner_id = fields.Many2one(
        comodel_name = 'res.partner',
        string = 'Comprador',
        required = True,
    )
    
    validity = fields.Integer(string='Validez (en dias)', default=7)
    date_deadline = fields.Date(string='Fecha Limite')