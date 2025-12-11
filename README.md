# Product Code Extension Module

An Odoo 18 module that extends product templates with a dedicated product code field. Enables better product identification and tracking across sales, purchases, and inventory operations.

## Features

- **Product Code Field** - Add unique product codes to product templates
- **Easy Identification** - Quickly identify products by code in all operations
- **Inventory Tracking** - Use product codes for better inventory management
- **Sales & Purchase Integration** - Product codes available in sales and purchase orders

## Installation

1. Copy the module to your Odoo addons directory
2. Update the module list in Odoo
3. Install the Product Code Extension module

## Usage

### Adding Product Codes
1. Go to Inventory → Products → Products
2. Open or create a product
3. In the "Product Code" field, enter a unique code for the product
4. Save the product

### Using Product Codes
- Product codes appear in:
  - Sales order lines
  - Purchase order lines
  - Inventory reports
  - Product searches

## Models

- `product.template` - Extended with product_code field

## Fields Added

### product.template
- `product_code` (Char) - Unique product code for identification

## Technical Details

- Product code is a character field for storing alphanumeric codes
- Can be used for barcode scanning and product identification
- Searchable for quick product lookup
- Inherited by product variants

## License

LGPL-3
