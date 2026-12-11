# Odoo 18 Custom Add-ons

Three independently installable add-ons for Odoo 18.0 that refine customer and vendor selection on orders and add monthly sales profitability reporting.

| Add-on | Technical name | Odoo dependencies | Source |
| --- | --- | --- | --- |
| Sale Customer Filter | `sale_customer_filter` | `sale` | [Manifest](sale_customer_filter/__manifest__.py) |
| Purchase Supplier Filter | `purchase_supplier_filter` | `purchase` | [Manifest](purchase_supplier_filter/__manifest__.py) |
| SmartStock Profit Analysis | `smartstock_profit_analysis` | `sale`, `sale_margin`, `product` | [Manifest](smartstock_profit_analysis/__manifest__.py) |

## Installation

Use a running Odoo 18.0 instance and a target database.

1. Add the absolute path to this repository to the comma-separated `addons_path` in your Odoo configuration. Keep the existing add-on paths and restart Odoo.
2. Enable developer mode, open **Apps**, and select **Update Apps List**.
3. Clear the default **Apps** search filter to find the two order filters. Search for the add-ons by name and install the ones you need.

From an Odoo source installation, you can also install all three add-ons from the directory containing `odoo-bin`. Use Odoo's Python environment and replace the configuration and database placeholders.

```bash
python odoo-bin -c "path/to/odoo.conf" -d "your_database" -i sale_customer_filter,purchase_supplier_filter,smartstock_profit_analysis --no-http --stop-after-init
```

## Order entry

- **Sales quotations and orders.** The **Customer** field lists contacts with a positive customer rank (`customer_rank > 0`). [Sales form extension](sale_customer_filter/views/sale_order_views.xml)
- **Requests for quotation and purchase orders.** The **Vendor** field lists contacts with a positive supplier rank (`supplier_rank > 0`). The order line product picker shows purchasable products with a vendor entry for the selected vendor. Eligible products must be shared or assigned to the order's company. [Purchase form extension](purchase_supplier_filter/views/purchase_order_views.xml)

## Profit Analysis

Users in the Sales Manager group (`sales_team.group_sale_manager`) can open **Sales → Profit Analysis**. The add-on grants this group read access to report rows across companies. [Report views](smartstock_profit_analysis/views/profit_analysis_views.xml) · [Access permissions](smartstock_profit_analysis/security/ir.model.access.csv)

- **List** shows monthly quantities, revenue, cost, gross profit, and margin for each row.
- **Graph** plots monthly revenue and gross profit.
- **Pivot** breaks down the monetary measures and quantities by product category, product, and month.

Search by product, category, or period, apply the **Current Year** filter, or group results by product, category, and month.

### Data and calculations

The report reads from a PostgreSQL view. It includes product lines from confirmed sales orders and excludes sections, notes, and down payments. Each row groups lines by product variant, product category, company, order currency, and the month of the order date. Monetary amounts use the order currency. [Report model](smartstock_profit_analysis/models/profit_analysis.py)

| Metric | Calculation |
| --- | --- |
| Quantity Sold | Sum of ordered quantities as recorded on the sales order lines |
| Revenue | Sum of untaxed line subtotals |
| Cost | Sum of each line's subtotal minus its margin |
| Gross Profit | Sum of sales order line margins provided by `sale_margin` |
| Profit Margin (%) | Gross profit divided by revenue, multiplied by 100. Zero when revenue is zero. |

## License

All three add-ons declare the LGPL-3 license in their manifests.
