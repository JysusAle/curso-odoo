from odoo import models,fields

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