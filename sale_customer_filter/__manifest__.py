{
    'name': 'Sale Customer Filter',
    'version': '18.0.1.0.0',
    'category': 'Sales',
    'summary': 'Display only customers in Sales Orders',
    'author': 'SmartStock',
    'license': 'LGPL-3',
    'depends': [
        'sale',
    ],
    'data': [
        'views/sale_order_views.xml',
    ],
    'installable': True,
    'application': False,
}
