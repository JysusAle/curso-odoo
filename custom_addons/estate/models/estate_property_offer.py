from odoo import models,fields,api
from odoo.exceptions import UserError   
from datetime import timedelta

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
    date_deadline = fields.Date(
        string='Fecha Limite',
        compute='_compute_date_deadline',
        inverse='_inverse_date_deadline',
        store=True)
    
    @api.depends('create_date','validity')
    def _compute_date_deadline(self):
        for record in self:
            if record.create_date:
                create_date = record.create_date.date()
            else:
                create_date = fields.Date.today()
            record.date_deadline = create_date + timedelta(days=record.validity)


    def _inverse_date_deadline(self):
        for record in self:
            if record.date_deadline:
                create_date = record.create_date.date()
            else: 
                create_date = fields.Date.today()
            delta  = record.date_deadline - create_date
            record.validity = delta.days

    @api.onchange('expected_price')
    def _onchange_expected_price(self):
        if self.expected_price and self.expected_price < self.property_id.expected_price:
            return {
                'warning': {
                    'title': "Precio bajo",
                    'message': "El precio de la oferta es menor que el precio esperado por el vendedor",
                    'type':'notification'
                }
            }
    def action_accept(self):
        for record in self : 
            existing_accepted = record.property_id.offer_ids.fltered(
            lambda o: o.status ==  'accepted' and o.id != record.id
            )
            if existing_accepted:
                raise UserError("Ya existe una oferta aceptada para esta propiedad")

            record.status = 'accepted'

            record.porperty.id.write({
                'selling_price': record.price,
                'buyer_id': record.partner_id.id,
                'state': 'offer_accepted',
            })
        return True 

    def action_refuse(self):
        for record in self:
            if record.status == 'accepted':
                raise UserError("No se puede rechazar una oferta aceptada")
            record.status = 'refused'
        return True
    
    @api.model_create_multi
    def create(self,vals_list):
        offers = super().create(vals_list)
        for offer in offers:
            prop = offer.property_id

            existing_offers = prop.offer_ids.filtered(lambda o: o.id != offer.id)

            if existing_offers:
                max_existing = max(existing_offers.mapped('price'))
                if offer.price < max_existing:
                    raise UserError(f'La oferta debe ser mayor que {max_existing:,.2f}'
                    f'(La oferta mas alta actual)')
            
            if prop.state == 'new':
                prop.state = 'offer_received'
        return offers
    