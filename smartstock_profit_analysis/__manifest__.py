{
    'name': 'SmartStock Profit Analysis',
    'version': '18.0.1.0.0',
    'category': 'Inventory',
    'summary': 'Analyze sales revenue, costs and profitability',
    'description': """
        SmartStock Profit Analysis
        - Revenue analysis
        - Product cost analysis
        - Gross profit calculation
        - Profit margin analysis
        - Monthly sales performance
    """,
    'author': 'SmartStock',
    'license': 'LGPL-3',
    'depends': [
        'sale',
        'sale_margin',
        'product',
    ],
    'data': [
        'security/ir.model.access.csv',
        'views/profit_analysis_views.xml',
    ],
    'installable': True,
    'application': True,
}
