{
    'name': 'Purchase Supplier Filter',
    'version': '18.0.1.0.0',
    'category': 'Purchase',
    'summary': 'Show only suppliers in purchase orders',
    'depends': ['purchase'],
    'data': [
        'views/purchase_order_views.xml',
    ],
    'installable': True,
    'application': False,
    'license': 'LGPL-3',
}