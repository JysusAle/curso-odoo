from odoo import models,fields, api
from odoo.exceptions import UserError   

class EstateProperty(models.Model):

    _name = 'estate.property'

    _description = 'Propiedad Inmobiliaria'

    name = fields.Char(
        string = 'Titulo',
        required = True,
        help = 'Nombre descriptivo de la propiedad'
    )
    description = fields.Text(string='Description')

    postcode = fields.Char(string='Codigo postal')

    expected_price = fields.Float(string='Precio Estimado', required = True)

    selling_price = fields.Float(string='Precio Estimado', redonly = True, copy = False)

    bedrooms = fields.Integer(string = 'bedrooms')

    living_area = fields.Integer(string='Superficie Habitable (en metros cuadrados)')

    facades = fields.Integer(string = 'facades')

    garage = fields.Boolean(string = 'Garage')

    garden = fields.Boolean(string = 'Garden')

    garden_area = fields.Integer(string = 'area en metros cuadrados')

    date_availability = fields.Date(string = 'Availible from', default= lambda self: fields.Date.add(fields.Date.today()))

    last_seen = fields.Datetime(string ='last time', copy = False, default = fields.Datetime.now, readonly = True)

    garden_orientation = fields.Selection(
        string = "Orientacion del jardiin",
        selection = [
            ('nort', 'Norte'),
            ('south', 'Sur'),
            ('est', 'Este'),
            ('west', 'Oeste'),
        ]
    )

    state = fields.Selection(
            string='Status',
            selection=[
                ('new', 'New'),
                ('offer_received', 'Offer Received'),
                ('offer_accepted', 'Offer Accepted'),
                ('sold', 'Sold'),
                ('canceled', 'Canceled')],default='new', copy=False, readonly=True,help='The status of the property')
    notes = fields.Text(string='Notes',default='New property, please add some notes here')
    active = fields.Boolean(string='Active', default=True)

    property_type_id = fields.Many2one(
        comodel_name= 'estate.property.type',
        string = 'Tipo de Propiedad',
    )

    seller_id = fields.Many2one(
        comodel_name = 'res.partner',
        string = 'Vendedor',
        default = lambda self: self.env.user,
    )

    buyer_id = fields.Many2one(
        comodel_name = 'res.partner',
        string = 'Comprador',
        readonly = True,
        copy = False,
    )

    tag_ids = fields.Many2many(
        comodel_name = 'estate.property.tag',
        string = 'Etiquetas',
    )

    offer_ids = fields.One2many(
        comodel_name = 'estate.property.offer',
        inverse_name = 'property_id',
        string = 'Ofertas',
    )

    total_area = fields.Integer(
        string='Superficie Total',
        compute='_compute_total_area'
    )

    @api.depends('living_area', 'garden_area')
    def _compute_total_area(self):
        for record in self:
            record.total_area = record.living_area + record.garden_area

    
    @api.depends('offer_ids.price')
    def _compute_best_price(self):
        for record in self: 
            if record.offer_ids:
                record.best_price = max(record.offer_ids.mapped('price'))
            else: 
                record.best_price = 0.0

    @api.onchange('garden')
    def _onchange_garden(self):
        if self.garden:
            self.garden_area = 10
            self.garden ='north'
        else: 
            self.garden_area = 0
            self.garden_orientation = False

    def action_sold(self):
        for record in self:
            if record.state == 'caceled':
                raise UserError("No se puede vender una propiedad cancelada")
            record.state = 'sold'
        return True


    def action_cancel(self):
        for record in self:
            if record.state == 'sold':
                raise UserError("No se puede vender una propiedad vendida")
            
            record.state = 'canceled'
        
        return True
    
    def action_view_offers(self):
        self.ensure_one()
        return{
            'type': 'ir.actions.act_window',
            'name': f'Ofertas para {self.name}',
            'res_model': 'estate.property.offer',
            'view_mode': 'tree,form',
            'domain': [('property_id', '=', self.id)],
            'context':{
                'default_property_id': self.id,
            },
        }