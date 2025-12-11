{
    'name': 'Product Code Extension',
    'version': '18.0.1.0.0',
    'category': 'Product',
    'summary': 'Add product code field under company in product form',
    'description': """
        This module adds a product code field under the company field
        in the product template form view.
    """,
    'author': 'Lindah',
    #'website': 'https://yourwebsite.com',
    'depends': ['product'],
    'data': [
        'views/product_template_views.xml',
    ],
    'installable': True,
    'application': False,
    'auto_install': False,
    'license': 'LGPL-3',
}