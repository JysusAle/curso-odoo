from odoo import models,fields

class EstatePropertyType(models.Model):
    _name='estate.property.tag'
    _description='Etiqueta de proṕiedad'
    _order='name'

    name = fields.Char(string='Nombre', required=True)
    color = fields.Integer(string='Color')

