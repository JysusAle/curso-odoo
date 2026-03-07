#manifest.py

{
    #nombre del adoon
    'name': 'Bienes Raices',

    #version del modulo
    'version': '19.0.1.0.0',

    'category': 'Real Estate/Brokerage',

    'summary': 'Gestion de propiedadaes',

    'description': """

        Modulo de bienes raices

        Este modulo gestiiona: 
        - Propiedades
        - Ofertas
        - Tipos de propiedad
        - Tags de propiedad

    """,

    'author': 'Jesus',

    'website': 'https://wwww.asimov.com',

    'depends': ['base'],

    'data': [
        'security/ir.model.access.csv',
        'views/estate_property_views.xml',
        'views/estate_property_type_views.xml',
        'views/estate_menus.xml',
    ],

    # en data el orden importa, se van cargando secuencialmente

    'demo': [],

    'application': True,

    'installable': True,

    'license': 'LGPL-3',
}