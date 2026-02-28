{
    'name': 'Purchase Bill Product Attachments',
    'version': '18.0.1.0.0',
    'summary': 'Attach product license/certification files when emailing vendor bills',
    'category': 'Accounting',
    'author': 'Almayida',
    'license': 'LGPL-3',
    'depends': ['account', 'product', 'mail'],
    'data': [
        'views/product_template_views.xml',
    ],
    'installable': True,
    'application': False,
}
