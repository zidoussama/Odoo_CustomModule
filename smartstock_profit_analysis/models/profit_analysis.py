
from odoo import fields, models, tools


class SmartStockProfitAnalysis(models.Model):
    _name = 'smartstock.profit.analysis'
    _description = 'SmartStock Profit Analysis'
    _auto = False
    _rec_name = 'product_id'
    _order = 'period desc, product_id'

    product_id = fields.Many2one(
        'product.product', string='Product', readonly=True
    )

    category_id = fields.Many2one(
        'product.category', string='Product Category', readonly=True
    )

    company_id = fields.Many2one(
        'res.company', string='Company', readonly=True
    )

    currency_id = fields.Many2one(
        'res.currency', string='Currency', readonly=True
    )

    period = fields.Date(string='Period', readonly=True)

    quantity_sold = fields.Float(
        string='Quantity Sold', readonly=True
    )

    revenue = fields.Monetary(
        string='Revenue',
        currency_field='currency_id',
        readonly=True
    )

    cost = fields.Monetary(
        string='Cost',
        currency_field='currency_id',
        readonly=True
    )

    gross_profit = fields.Monetary(
        string='Gross Profit',
        currency_field='currency_id',
        readonly=True
    )

    profit_margin = fields.Float(
        string='Profit Margin (%)',
        readonly=True,
        digits=(16, 2)
    )

    def init(self):
        tools.drop_view_if_exists(self.env.cr, self._table)

        self.env.cr.execute("""
            CREATE OR REPLACE VIEW smartstock_profit_analysis AS (
                SELECT
                    MIN(sol.id) AS id,

                    sol.product_id AS product_id,
                    pt.categ_id AS category_id,
                    so.company_id AS company_id,
                    so.currency_id AS currency_id,

                    DATE_TRUNC('month', so.date_order)::date
                        AS period,

                    SUM(sol.product_uom_qty)
                        AS quantity_sold,

                    SUM(sol.price_subtotal)
                        AS revenue,

                    SUM(sol.price_subtotal - sol.margin)
                        AS cost,

                    SUM(sol.margin)
                        AS gross_profit,

                    CASE
                        WHEN SUM(sol.price_subtotal) = 0 THEN 0
                        ELSE
                            SUM(sol.margin) * 100.0
                            / SUM(sol.price_subtotal)
                    END AS profit_margin

                FROM sale_order_line sol

                INNER JOIN sale_order so
                    ON so.id = sol.order_id

                INNER JOIN product_product pp
                    ON pp.id = sol.product_id

                INNER JOIN product_template pt
                    ON pt.id = pp.product_tmpl_id

                WHERE
                    so.state = 'sale'
                    AND sol.product_id IS NOT NULL
                    AND sol.display_type IS NULL
                    AND COALESCE(sol.is_downpayment, FALSE) = FALSE

                GROUP BY
                    sol.product_id,
                    pt.categ_id,
                    so.company_id,
                    so.currency_id,
                    DATE_TRUNC('month', so.date_order)
            )
        """)
